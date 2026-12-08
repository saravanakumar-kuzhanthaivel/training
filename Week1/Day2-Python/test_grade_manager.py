
import unittest
from unittest.mock import patch
from io import StringIO

import grade_manager as gm


class TestGradeManager(unittest.TestCase):

    def setUp(self):
        """Reset student data before every test."""
        gm.students.clear()

    # ----------------------------------
    # Test 1: Add student
    # ----------------------------------
    def test_add_student(self):
        gm.add_student("Arun", 85)

        self.assertEqual(len(gm.students), 1)
        self.assertEqual(gm.students[0]["name"], "Arun")
        self.assertEqual(gm.students[0]["marks"], 85)

    # ----------------------------------
    # Test 2: Grade calculation
    # ----------------------------------
    def test_grade_calculation(self):

        test_cases = [
            (95, "A"),
            (85, "B"),
            (75, "C"),
            (65, "D"),
            (45, "E"),
            (90, "A"),
            (80, "B"),
            (70, "C"),
            (60, "D")
        ]

        for marks, expected_grade in test_cases:
            with self.subTest(marks=marks):
                self.assertEqual(
                    gm.get_grade(marks),
                    expected_grade
                )

    # ----------------------------------
    # Test 3: Valid student input
    # ----------------------------------
    @patch("builtins.input", side_effect=["Arun", "85"])
    def test_valid_student_input(self, mock_input):

        gm.get_student_data()

        self.assertEqual(len(gm.students), 1)
        self.assertEqual(gm.students[0]["name"], "Arun")
        self.assertEqual(gm.students[0]["marks"], 85.0)

    # ----------------------------------
    # Test 4: Empty student name
    # ----------------------------------
    @patch("builtins.input", side_effect=["", "85", "Arun", "85"])
    @patch("sys.stdout", new_callable=StringIO)
    def test_empty_student_name(self, mock_stdout, mock_input):

        gm.get_student_data()

        self.assertEqual(len(gm.students), 1)
        self.assertEqual(gm.students[0]["name"], "Arun")
        self.assertIn("Invalid input", mock_stdout.getvalue())

    # ----------------------------------
    # Test 5: Marks below zero
    # ----------------------------------
    @patch("builtins.input", side_effect=["Arun", "-10", "Arun", "85"])
    @patch("sys.stdout", new_callable=StringIO)
    def test_negative_marks(self, mock_stdout, mock_input):

        gm.get_student_data()

        self.assertEqual(len(gm.students), 1)
        self.assertIn("Invalid input", mock_stdout.getvalue())

    # ----------------------------------
    # Test 6: Marks above 100
    # ----------------------------------
    @patch("builtins.input", side_effect=["Arun", "110", "Arun", "85"])
    @patch("sys.stdout", new_callable=StringIO)
    def test_marks_above_100(self, mock_stdout, mock_input):

        gm.get_student_data()

        self.assertEqual(len(gm.students), 1)
        self.assertIn("Invalid input", mock_stdout.getvalue())

    # ----------------------------------
    # Test 7: Decimal marks
    # ----------------------------------
    @patch("builtins.input", side_effect=["Arun", "89.5"])
    def test_decimal_marks(self, mock_input):

        gm.get_student_data()

        self.assertEqual(gm.students[0]["marks"], 89.5)

    # ----------------------------------
    # Test 8: Display student results
    # ----------------------------------
    @patch("sys.stdout", new_callable=StringIO)
    def test_show_results(self, mock_stdout):

        gm.add_student("Arun", 90)
        gm.add_student("Bala", 80)
        gm.add_student("Kumar", 70)

        gm.show_results(gm.students)

        output = mock_stdout.getvalue()

        self.assertIn("Arun", output)
        self.assertIn("Bala", output)
        self.assertIn("Kumar", output)
        self.assertIn("Average: 80.00", output)
        self.assertIn("Highest: 90.0", output)
        self.assertIn("Lowest: 70.0", output)

    # ----------------------------------
    # Test 9: Empty student results
    # ----------------------------------
    @patch("sys.stdout", new_callable=StringIO)
    def test_empty_results(self, mock_stdout):

        gm.show_results([])

        output = mock_stdout.getvalue()

        self.assertIn("Student Results", output)
        self.assertNotIn("Average:", output)

    # ----------------------------------
    # Test 10: Main menu exit
    # ----------------------------------
    @patch("builtins.input", side_effect=["3"])
    @patch("sys.stdout", new_callable=StringIO)
    def test_exit_program(self, mock_stdout, mock_input):

        gm.main()

        output = mock_stdout.getvalue()

        self.assertIn("Exiting the program", output)

    # ----------------------------------
    # Test 11: Invalid menu option
    # ----------------------------------
    @patch("builtins.input", side_effect=["9", "3"])
    @patch("sys.stdout", new_callable=StringIO)
    def test_invalid_menu_option(self, mock_stdout, mock_input):

        gm.main()

        output = mock_stdout.getvalue()

        self.assertIn("Invalid choice", output)

    # ----------------------------------
    # Test 12: Show results without students
    # ----------------------------------
    @patch("builtins.input", side_effect=["2", "3"])
    @patch("sys.stdout", new_callable=StringIO)
    def test_show_results_without_students(
        self, mock_stdout, mock_input
    ):

        gm.main()

        output = mock_stdout.getvalue()

        self.assertIn(
            "No student data available",
            output
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
