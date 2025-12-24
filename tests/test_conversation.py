"""
Unit tests for conversation manager.

Tests conversation state management and flow control.
"""

import pytest
from services.conversation import ConversationManager, CandidateInfo, STAGES


class TestCandidateInfo:
    """Test CandidateInfo dataclass."""
    
    def test_incomplete_info(self):
        """Test incomplete candidate info."""
        info = CandidateInfo()
        assert not info.is_complete()
    
    def test_complete_info(self):
        """Test complete candidate info."""
        info = CandidateInfo(
            full_name="John Doe",
            email="john@example.com",
            phone="+1-555-0123",
            experience_years=5,
            desired_position="Developer",
            location="SF"
        )
        assert info.is_complete()
    
    def test_to_dict(self):
        """Test conversion to dictionary."""
        info = CandidateInfo(full_name="Test")
        data = info.to_dict()
        assert isinstance(data, dict)
        assert data["full_name"] == "Test"


class TestConversationManager:
    """Test ConversationManager class."""
    
    def test_initialization(self):
        """Test manager initialization."""
        manager = ConversationManager()
        assert len(manager.messages) == 0
        assert manager.current_stage == STAGES["GREETING"]
        assert not manager.conversation_started
    
    def test_add_message(self):
        """Test adding messages."""
        manager = ConversationManager()
        manager.add_message("user", "Hello")
        manager.add_message("assistant", "Hi there")
        
        assert len(manager.messages) == 2
        assert manager.messages[0]["role"] == "user"
        assert manager.messages[1]["role"] == "assistant"
    
    def test_invalid_role(self):
        """Test adding message with invalid role."""
        manager = ConversationManager()
        with pytest.raises(ValueError):
            manager.add_message("invalid", "Test")
    
    def test_exit_detection(self):
        """Test exit intent detection."""
        manager = ConversationManager()
        
        assert manager.check_exit_intent("bye")
        assert manager.check_exit_intent("I want to quit")
        assert manager.check_exit_intent("goodbye")
        assert not manager.check_exit_intent("I'm fine")
    
    def test_stage_update(self):
        """Test stage updates."""
        manager = ConversationManager()
        manager.update_stage(STAGES["INFO_COLLECTION"])
        assert manager.current_stage == STAGES["INFO_COLLECTION"]
    
    def test_update_candidate_info(self):
        """Test updating candidate information."""
        manager = ConversationManager()
        manager.update_candidate_info("full_name", "Jane Doe")
        assert manager.candidate_info.full_name == "Jane Doe"
    
    def test_tech_stack_addition(self):
        """Test adding tech stack."""
        manager = ConversationManager()
        manager.add_tech_stack(["Python", "Django"])
        assert len(manager.candidate_info.tech_stack) == 2
        assert "Python" in manager.candidate_info.tech_stack
    
    def test_reset(self):
        """Test conversation reset."""
        manager = ConversationManager()
        manager.add_message("user", "Test")
        manager.update_candidate_info("full_name", "Test")
        
        manager.reset()
        
        assert len(manager.messages) == 0
        assert manager.candidate_info.full_name is None
        assert manager.current_stage == STAGES["GREETING"]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
