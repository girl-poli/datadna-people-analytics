import json, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class Employee360Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.d=json.loads((ROOT/'data/processed/employee360.json').read_text(encoding='utf-8'))
 def test_population(self):
  self.assertEqual(len(self.d['employees']),5492)
  self.assertEqual(sum(not e[1] and bool(e[6]) and e[6][-1][8] and e[6][-1][0]==self.d['asof'] for e in self.d['employees'].values()),2801)
 def test_history(self):
  for e in self.d['employees'].values():
   dates=[r[0] for r in e[6]];self.assertEqual(dates,sorted(set(dates)))
   for r in e[6]: self.assertIn(r[1],self.d['jobs']);self.assertIn(r[2],self.d['sites'])
 def test_no_sensitive_survey_or_health_fields(self):
  self.assertEqual(set(self.d),{'employees','jobs','grades','sites','asof'})
  self.assertTrue(all(len(e)==7 for e in self.d['employees'].values()))
