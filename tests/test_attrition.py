import json, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class AttritionTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.d=json.loads((ROOT/'data/processed/attrition.json').read_text())
 def test_departures(self):
  self.assertEqual(len(self.d['leavers']),2691)
  self.assertEqual(sum(r[11]=='Voluntary' for r in self.d['leavers']),2224)
  self.assertEqual(sum(r[12] for r in self.d['monthly']),2224)
 def test_talent(self):
  h=[r for r in self.d['leavers'] if r[0]>='2025-10-01' and r[11]=='Voluntary' and r[15]]
  self.assertEqual(len(h),103)
 def test_cohort(self):
  self.assertEqual(len(self.d['cohort']),1920)
  self.assertTrue(all(r[0]<='2025-09-30' and r[8]!='Internal' for r in self.d['cohort']))
 def test_export(self):
  self.assertNotIn('employee_id',self.d['leaver_cols'])
  s=(ROOT/'frontend/assets/js/attrition-data.js').read_text(encoding='utf8');self.assertEqual(json.loads(s.removeprefix('window.ATTRITION_DATA=').strip().removesuffix(';')),self.d)
