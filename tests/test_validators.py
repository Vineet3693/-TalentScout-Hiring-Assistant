"""
Unit tests for input validators.

Tests email, phone, name, and experience validation.
"""

import pytest
from utils.validators import InputValidator


class TestEmailValidation:
    """Test email validation."""
    
    def test_valid_email(self):
        """Test valid email addresses."""
        valid_emails = [
            "test@example.com",
            "user.name@company.co.uk",
            "john+tag@domain.com"
        ]
        
        for email in valid_emails:
            is_valid, error = InputValidator.validate_email(email)
            assert is_valid, f"Expected {email} to be valid"
            assert error is None
    
    def test_invalid_email(self):
        """Test invalid email addresses."""
        invalid_emails = [
            "notanemail",
            "@example.com",
            "user@",
            "user @example.com"
        ]
        
        for email in invalid_emails:
            is_valid, error = InputValidator.validate_email(email)
            assert not is_valid, f"Expected {email} to be invalid"
            assert error is not None


class TestPhoneValidation:
    """Test phone number validation."""
    
    def test_valid_phone(self):
        """Test valid phone numbers."""
        valid_phones = [
            "+1-555-0123",
            "+91-9876543210",
            "5550123456"
        ]
        
        for phone in valid_phones:
            is_valid, error = InputValidator.validate_phone(phone)
            assert is_valid or error is None, f"Expected {phone} to be valid or parseable"
    
    def test_invalid_phone(self):
        """Test invalid phone numbers."""
        invalid_phones = [
            "123",  # Too short
            "abcdefghij",  # Not numeric
        ]
        
        for phone in invalid_phones:
            is_valid, error = InputValidator.validate_phone(phone)
            assert not is_valid


class TestExperienceValidation:
    """Test experience validation."""
    
    def test_valid_experience(self):
        """Test valid experience values."""
        valid_experiences = ["0", "5", "10", "25"]
        
        for exp in valid_experiences:
            is_valid, error, value = InputValidator.validate_experience(exp)
            assert is_valid
            assert error is None
            assert value == int(exp)
    
    def test_invalid_experience(self):
        """Test invalid experience values."""
        invalid_experiences = [
            "-5",  # Negative
            "100",  # Too high
            "abc",  # Not a number
        ]
        
        for exp in invalid_experiences:
            is_valid, error, value = InputValidator.validate_experience(exp)
            assert not is_valid
            assert error is not None


class TestNameValidation:
    """Test name validation."""
    
    def test_valid_name(self):
        """Test valid names."""
        valid_names = ["John Doe", "Jane", "Robert Smith Jr."]
        
        for name in valid_names:
            is_valid, error = InputValidator.validate_name(name)
            assert is_valid
            assert error is None
    
    def test_invalid_name(self):
        """Test invalid names."""
        invalid_names = [
            "",  # Empty
            "A",  # Too short
            "123",  # No letters
        ]
        
        for name in invalid_names:
            is_valid, error = InputValidator.validate_name(name)
            assert not is_valid
            assert error is not None


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
