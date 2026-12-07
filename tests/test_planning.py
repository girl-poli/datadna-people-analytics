import json, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class PlanningTests(unittest.TestCase):
 def setUp(self): self.rows=json.loads((ROOT/'data/processed/planning.json').read_text())['sites']
 def test_population(self):
  self.assertEqual(len(self.rows),64); self.assertEqual(sum(r['hc'] for r in self.rows),2801); self.assertEqual(sum(r['planned'] for r in self.rows),2870)
 def test_payroll(self): self.assertAlmostEqual(sum(r['pay'] for r in self.rows),67529570.25,places=2)
 def test_turnover(self):
  self.assertEqual(sum(r['vol'] for r in self.rows),644); self.assertEqual(sum(r['exits'] for r in self.rows),801); self.assertEqual(sum(r['months'] for r in self.rows),33553)
