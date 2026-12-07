import unittest,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class ExperienceTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.d=json.loads((ROOT/'data/processed/experience.json').read_text())
 def test_headcount(self):
  self.assertEqual(len(self.d['work']),2801)
  self.assertEqual(sum(x['hc'] for x in self.d['monthly'] if x['month_end_date']=='2026-09-30'),2801)
 def test_cohort(self):
  self.assertEqual(len(self.d['career']),2202)
  self.assertEqual(sum(x['review'] for x in self.d['career']),320)
  self.assertAlmostEqual(sum(x['review_cost'] for x in self.d['career']),287028.08,places=2)
 def test_survey(self):
  expected={'October 2024':(1604,507,573),'October 2025':(1653,609,503),'June 2026':(1691,580,500)}
  for wave,counts in expected.items():
   rows=[r for r in self.d['survey'] if r['survey_wave']==wave]
   self.assertEqual(tuple(sum(r[k] for r in rows) for k in ('n','p','d')),counts)
  self.assertTrue(any(r['n']<10 for r in self.d['survey']))
  for wave,counts in expected.items():
   rows=[r for r in self.d['survey_slices'] if r['survey_wave']==wave]
   self.assertEqual(tuple(sum(r[k] for r in rows) for k in ('n','p','d')),counts)
 def test_model(self):
  v=self.d['validation'];self.assertEqual(v['n'],2789);self.assertEqual(v['actual'],252)
  self.assertTrue(all(0<=x['estimate']<=1 for x in self.d['model']))
 def test_export(self):
  self.assertNotIn('employee_id',self.d['work'][0]);self.assertNotIn('employee_id',self.d['career'][0])
  s=(ROOT/'frontend/assets/js/experience-data.js').read_text();self.assertEqual(json.loads(s.removeprefix('window.EXPERIENCE_DATA=').strip().removesuffix(';')),self.d)
