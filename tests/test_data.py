import unittest,json,csv
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class DataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.d=json.loads((ROOT/'data/processed/recruitment.json').read_text(encoding='utf8'))
    def test_requisitions(self):
        self.assertEqual(len(self.d['req']),2921)
        filled=[r for r in self.d['req'] if r[8]=='Filled']
        self.assertEqual(len(filled),2769)
        self.assertEqual(sum(r[0]=='Internal' for r in filled),117)
    def test_sites(self): self.assertEqual(len(self.d['sites']),64)
    def test_frontend_data(self):
        js=(ROOT/'frontend/assets/js/recruitment-data.js').read_text(encoding='utf8')
        self.assertEqual(json.loads(js.removeprefix('window.PEOPLE_DATA=').strip().removesuffix(';')),self.d)
if __name__=='__main__': unittest.main()
