"""
Unit tests for LLM service.

Tests prompt loading and service initialization.
"""

import pytest
from pathlib import Path
from services.llm_service import LLMService


class TestPromptLoading:
    """Test prompt file loading."""
    
    def test_prompt_files_exist(self):
        """Verify all required prompt files exist."""
        prompts_dir = Path("prompts")
        required_prompts = [
            "system_prompt.txt",
            "info_gathering.txt",
            "tech_questions.txt"
        ]
        
        for prompt_file in required_prompts:
            assert (prompts_dir / prompt_file).exists(), f"{prompt_file} not found"


class TestLLMService:
    """Test LLM service initialization."""
    
    def test_service_requires_api_key(self):
        """Test that service requires GROQ_API_KEY."""
        import os
        original_key = os.getenv("GROQ_API_KEY")
        
        # Temporarily remove key
        if "GROQ_API_KEY" in os.environ:
            del os.environ["GROQ_API_KEY"]
        
        with pytest.raises(ValueError, match="GROQ_API_KEY"):
            LLMService()
        
        # Restore key
        if original_key:
            os.environ["GROQ_API_KEY"] = original_key


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
