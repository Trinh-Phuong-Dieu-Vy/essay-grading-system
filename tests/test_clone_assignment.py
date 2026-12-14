import unittest
from services.clone_assignment_service import CloneAssignmentService

class TestCloneAssignment(unittest.TestCase):
    def test_clone_nonexistent_raises_error(self):
        svc = CloneAssignmentService()
        with self.assertRaises(ValueError):
            svc.clone_assignment_with_rubrics(999999, 1, "Bản sao lỗi")

if __name__ == "__main__":
    unittest.main()