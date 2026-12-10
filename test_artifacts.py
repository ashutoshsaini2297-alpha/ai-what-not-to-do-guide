import csv,unittest
from pathlib import Path
class RiskGuideTests(unittest.TestCase):
 def test_risk_register_schema_and_example(self):
  with Path('risk_review_template.csv').open(newline='') as f: rows=list(csv.DictReader(f))
  self.assertTrue(rows)
  for c in ['use_case','harm_scenario','severity_1_5','likelihood_1_5','owner']: self.assertIn(c,rows[0])
  self.assertTrue(rows[0]['harm_scenario'])
 def test_failure_modes_document_exists(self): self.assertGreater(len(Path('healthcare_ai_failure_modes.md').read_text()),1000)
if __name__=='__main__': unittest.main()
