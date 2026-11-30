import unittest
from services.validation_service import ValidationService

class TestValidation(unittest.TestCase):
    def test_valid_filename(self):
        v = ValidationService()
        ok, _ = v.validate_filename("21T102001_NguyenVanA.docx")
        self.assertTrue(ok)

    def test_invalid_filename(self):
        v = ValidationService()
        ok, _ = v.validate_filename("bailamcuatoi.pdf")
        self.assertFalse(ok)
