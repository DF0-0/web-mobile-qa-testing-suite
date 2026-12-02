import os
import sys
import unittest
import openpyxl

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))
import qa_auditor


class TestQASuiteIntegrity(unittest.TestCase):
    def setUp(self):
        self.tcs, self.bugs = qa_auditor.load_suite()
        self.report = qa_auditor.audit_suite(self.tcs, self.bugs)

    def test_zero_duplicates_and_valid_traceability(self):
        self.assertEqual(self.report["duplicate_test_cases"], [])
        self.assertEqual(self.report["duplicate_bugs"], [])
        self.assertEqual(self.report["broken_bug_links"], [])
        self.assertEqual(self.report["unlinked_failures"], [])

    def test_counts_and_release_gate(self):
        self.assertEqual(self.report["total_test_cases"], 32)
        self.assertEqual(self.report["total_bugs"], 12)
        self.assertEqual(self.report["critical_open"], 2)
        self.assertEqual(self.report["release_verdict"], "NO-GO")

    def test_excel_deliverable_structure_and_formulas(self):
        base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        xlsx = os.path.join(base, "deliverables", "03_QA_Testing_Suite_And_Bug_Tracker.xlsx")
        self.assertTrue(os.path.exists(xlsx))
        wb = openpyxl.load_workbook(xlsx, data_only=False)
        self.assertEqual(wb.sheetnames, ["Executive_Summary", "Test_Cases_Matrix", "Bug_Reports_Log", "Browser_Device_Matrix"])
        ws = wb["Executive_Summary"]
        self.assertTrue(str(ws["B6"].value).startswith("=COUNTA("))
        self.assertTrue(str(ws["C6"].value).startswith("=COUNTIF("))


if __name__ == "__main__":
    unittest.main()
