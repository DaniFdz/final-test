#!/usr/bin/env python3
"""
Unit tests for greet.py
"""

import unittest
from unittest.mock import patch
from io import StringIO

from greet import get_name, create_greeting, main


class TestCreateGreeting(unittest.TestCase):
    """Tests for the create_greeting function."""
    
    def test_greeting_with_name(self):
        """Test greeting with a normal name."""
        result = create_greeting("Alice")
        self.assertEqual(result, "Hello, Alice! Welcome!")
    
    def test_greeting_with_empty_name(self):
        """Test greeting with an empty string."""
        result = create_greeting("")
        self.assertEqual(result, "Hello, stranger! Welcome!")
    
    def test_greeting_with_whitespace_only(self):
        """Test greeting with whitespace-only name (treated as empty after strip)."""
        result = create_greeting("   ")
        # Note: create_greeting doesn't strip, but get_name does
        self.assertEqual(result, "Hello,    ! Welcome!")
    
    def test_greeting_with_special_characters(self):
        """Test greeting with special characters in name."""
        result = create_greeting("O'Brien")
        self.assertEqual(result, "Hello, O'Brien! Welcome!")


class TestGetName(unittest.TestCase):
    """Tests for the get_name function."""
    
    @patch('builtins.input', return_value='Bob')
    def test_get_name_normal(self, mock_input):
        """Test getting a normal name."""
        result = get_name()
        self.assertEqual(result, "Bob")
        mock_input.assert_called_once_with("What is your name? ")
    
    @patch('builtins.input', return_value='  Carol  ')
    def test_get_name_strips_whitespace(self, mock_input):
        """Test that whitespace is stripped from input."""
        result = get_name()
        self.assertEqual(result, "Carol")
    
    @patch('builtins.input', side_effect=EOFError)
    def test_get_name_eof(self, mock_input):
        """Test handling of EOF."""
        with self.assertRaises(EOFError) as context:
            get_name()
        self.assertEqual(str(context.exception), "No input provided")
    
    @patch('builtins.input', side_effect=KeyboardInterrupt)
    def test_get_name_keyboard_interrupt(self, mock_input):
        """Test handling of Ctrl+C."""
        with self.assertRaises(KeyboardInterrupt) as context:
            get_name()
        self.assertEqual(str(context.exception), "Input cancelled by user")


class TestMain(unittest.TestCase):
    """Tests for the main function."""
    
    @patch('builtins.input', return_value='Dave')
    @patch('sys.stdout', new_callable=StringIO)
    def test_main_success(self, mock_stdout, mock_input):
        """Test successful execution."""
        exit_code = main()
        self.assertEqual(exit_code, 0)
        self.assertEqual(mock_stdout.getvalue(), "Hello, Dave! Welcome!\n")
    
    @patch('builtins.input', return_value='')
    @patch('sys.stdout', new_callable=StringIO)
    def test_main_empty_name(self, mock_stdout, mock_input):
        """Test with empty name input."""
        exit_code = main()
        self.assertEqual(exit_code, 0)
        self.assertEqual(mock_stdout.getvalue(), "Hello, stranger! Welcome!\n")
    
    @patch('builtins.input', side_effect=EOFError)
    @patch('sys.stderr', new_callable=StringIO)
    def test_main_eof_error(self, mock_stderr, mock_input):
        """Test EOF error handling in main."""
        exit_code = main()
        self.assertEqual(exit_code, 1)
        self.assertIn("Error", mock_stderr.getvalue())
    
    @patch('builtins.input', side_effect=KeyboardInterrupt)
    @patch('sys.stderr', new_callable=StringIO)
    def test_main_keyboard_interrupt(self, mock_stderr, mock_input):
        """Test Ctrl+C handling in main."""
        exit_code = main()
        self.assertEqual(exit_code, 1)
        self.assertIn("Goodbye", mock_stderr.getvalue())


if __name__ == "__main__":
    unittest.main()
