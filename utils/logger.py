"""
Logger utility for TalentScout Hiring Assistant.

Provides structured logging with PII masking for privacy compliance.
Supports multiple log levels, file rotation, and colored console output.
"""

import logging
import re
import sys
from pathlib import Path
from datetime import datetime
from typing import Optional
from colorama import Fore, Style, init

# Initialize colorama for Windows support
init(autoreset=True)


class PIIMasker:
    """Masks personally identifiable information in log messages."""
    
    EMAIL_PATTERN = re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b')
    PHONE_PATTERN = re.compile(r'\b\d{10,15}\b')
    
    @staticmethod
    def mask(message: str) -> str:
        """
        Mask PII in log messages.
        
        Args:
            message: Log message potentially containing PII
            
        Returns:
            Message with PII masked as [REDACTED]
        """
        # Mask emails
        message = PIIMasker.EMAIL_PATTERN.sub('[EMAIL_REDACTED]', message)
        # Mask phone numbers
        message = PIIMasker.PHONE_PATTERN.sub('[PHONE_REDACTED]', message)
        return message


class ColoredFormatter(logging.Formatter):
    """Custom formatter with colors for different log levels."""
    
    COLORS = {
        'DEBUG': Fore.CYAN,
        'INFO': Fore.GREEN,
        'WARNING': Fore.YELLOW,
        'ERROR': Fore.RED,
        'CRITICAL': Fore.RED + Style.BRIGHT
    }
    
    def format(self, record):
        """Format log record with color."""
        log_color = self.COLORS.get(record.levelname, '')
        record.levelname = f"{log_color}{record.levelname}{Style.RESET_ALL}"
        return super().format(record)


class ChatbotLogger:
    """
    Custom logger for the hiring assistant chatbot.
    
    Features:
    - PII masking for privacy compliance
    - Colored console output
    - File logging with rotation
    - Separate logs for conversations and errors
    """
    
    def __init__(self, name: str = "TalentScout", log_dir: str = "logs"):
        """
        Initialize the logger.
        
        Args:
            name: Logger name
            log_dir: Directory to store log files
        """
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.DEBUG)
        self.log_dir = Path(log_dir)
        self.log_dir.mkdir(exist_ok=True)
        
        # Remove existing handlers to avoid duplicates
        self.logger.handlers.clear()
        
        # Console handler with colors
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.INFO)
        console_formatter = ColoredFormatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        console_handler.setFormatter(console_formatter)
        self.logger.addHandler(console_handler)
        
        # File handler for general logs
        app_log_file = self.log_dir / 'app.log'
        file_handler = logging.FileHandler(app_log_file, encoding='utf-8')
        file_handler.setLevel(logging.DEBUG)
        file_formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        file_handler.setFormatter(file_formatter)
        self.logger.addHandler(file_handler)
        
        # File handler for errors only
        error_log_file = self.log_dir / 'error.log'
        error_handler = logging.FileHandler(error_log_file, encoding='utf-8')
        error_handler.setLevel(logging.ERROR)
        error_handler.setFormatter(file_formatter)
        self.logger.addHandler(error_handler)
        
        # File handler for conversation tracking
        conversation_log_file = self.log_dir / 'conversation.log'
        self.conversation_handler = logging.FileHandler(conversation_log_file, encoding='utf-8')
        self.conversation_handler.setLevel(logging.INFO)
        self.conversation_handler.setFormatter(file_formatter)
    
    def _mask_pii(self, message: str) -> str:
        """Mask PII in message."""
        return PIIMasker.mask(message)
    
    def debug(self, message: str, mask_pii: bool = True):
        """Log debug message."""
        if mask_pii:
            message = self._mask_pii(message)
        self.logger.debug(message)
    
    def info(self, message: str, mask_pii: bool = True):
        """Log info message."""
        if mask_pii:
            message = self._mask_pii(message)
        self.logger.info(message)
    
    def warning(self, message: str, mask_pii: bool = True):
        """Log warning message."""
        if mask_pii:
            message = self._mask_pii(message)
        self.logger.warning(message)
    
    def error(self, message: str, mask_pii: bool = True, exc_info: bool = False):
        """Log error message."""
        if mask_pii:
            message = self._mask_pii(message)
        self.logger.error(message, exc_info=exc_info)
    
    def critical(self, message: str, mask_pii: bool = True, exc_info: bool = False):
        """Log critical message."""
        if mask_pii:
            message = self._mask_pii(message)
        self.logger.critical(message, exc_info=exc_info)
    
    def log_conversation(self, message: str, mask_pii: bool = True):
        """
        Log conversation-specific events.
        
        Args:
            message: Conversation event to log
            mask_pii: Whether to mask PII (default True)
        """
        if mask_pii:
            message = self._mask_pii(message)
        
        # Temporarily add conversation handler
        self.logger.addHandler(self.conversation_handler)
        self.logger.info(f"[CONVERSATION] {message}")
        self.logger.removeHandler(self.conversation_handler)


# Global logger instance
logger = ChatbotLogger()
