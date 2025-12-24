"""
Validation utilities for user input.

Provides validators for email, phone numbers, and other candidate information.
"""

import re
from typing import Tuple, Optional
from email_validator import validate_email, EmailNotValidError
import phonenumbers
from utils.logger import logger


class InputValidator:
    """Validates various types of user input."""
    
    @staticmethod
    def validate_email(email: str) -> Tuple[bool, Optional[str]]:
        """
        Validate email address format.
        
        Args:
            email: Email address to validate
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        try:
            # Validate and normalize
            validated = validate_email(email, check_deliverability=False)
            logger.info(f"Email validation passed for: {validated.normalized}")
            return True, None
        except EmailNotValidError as e:
            logger.warning(f"Email validation failed: {str(e)}")
            return False, str(e)
    
    @staticmethod
    def validate_phone(phone: str) -> Tuple[bool, Optional[str]]:
        """
        Validate phone number format.
        
        Args:
            phone: Phone number to validate
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        try:
            # Try parsing with different country codes
            parsed = None
            for region in ['US', 'IN', 'GB', 'CA', None]:
                try:
                    parsed = phonenumbers.parse(phone, region)
                    if phonenumbers.is_valid_number(parsed):
                        logger.info(f"Phone validation passed: {phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.INTERNATIONAL)}")
                        return True, None
                except phonenumbers.NumberParseException:
                    continue
            
            logger.warning(f"Phone validation failed for: {phone}")
            return False, "Invalid phone number format. Please include country code or use a valid format."
        except Exception as e:
            logger.error(f"Phone validation error: {str(e)}")
            return False, f"Error validating phone: {str(e)}"
    
    @staticmethod
    def validate_experience(experience: str) -> Tuple[bool, Optional[str], Optional[int]]:
        """
        Validate years of experience.
        
        Args:
            experience: Years of experience as string
            
        Returns:
            Tuple of (is_valid, error_message, parsed_value)
        """
        try:
            years = int(experience)
            if years < 0:
                logger.warning(f"Negative experience years: {years}")
                return False, "Years of experience cannot be negative.", None
            if years > 50:
                logger.warning(f"Unrealistic experience years: {years}")
                return False, "Years of experience seems unrealistic (>50 years).", None
            
            logger.info(f"Experience validation passed: {years} years")
            return True, None, years
        except ValueError:
            logger.warning(f"Invalid experience format: {experience}")
            return False, "Please enter a valid number for years of experience.", None
    
    @staticmethod
    def validate_name(name: str) -> Tuple[bool, Optional[str]]:
        """
        Validate full name.
        
        Args:
            name: Full name to validate
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        if not name or len(name.strip()) < 2:
            logger.warning(f"Name too short: {name}")
            return False, "Name must be at least 2 characters long."
        
        # Check if name contains at least some letters
        if not re.search(r'[a-zA-Z]', name):
            logger.warning(f"Name contains no letters: {name}")
            return False, "Name must contain letters."
        
        logger.info(f"Name validation passed: {name}")
        return True, None
    
    @staticmethod
    def validate_non_empty(value: str, field_name: str) -> Tuple[bool, Optional[str]]:
        """
        Validate that a field is not empty.
        
        Args:
            value: Value to check
            field_name: Name of the field for error messages
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        if not value or not value.strip():
            logger.warning(f"Empty field: {field_name}")
            return False, f"{field_name} cannot be empty."
        
        return True, None
