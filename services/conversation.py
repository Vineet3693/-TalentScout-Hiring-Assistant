"""
Conversation Manager for TalentScout Hiring Assistant.

Manages conversation state, context, and flow control.
"""

from typing import Dict, List, Optional, Any
from dataclasses import dataclass, field, asdict
from datetime import datetime
import json
from pathlib import Path
from utils.logger import logger
from utils.constants import SESSION_KEYS, STAGES, REQUIRED_INFO, EXIT_KEYWORDS


@dataclass
class CandidateInfo:
    """Data class for candidate information."""
    full_name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    experience_years: Optional[int] = None
    desired_position: Optional[str] = None
    location: Optional[str] = None
    tech_stack: List[str] = field(default_factory=list)
    
    def is_complete(self) -> bool:
        """Check if all required fields are filled."""
        return all([
            self.full_name,
            self.email,
            self.phone,
            self.experience_years is not None,
            self.desired_position,
            self.location
        ])
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return asdict(self)


class ConversationManager:
    """
    Manages conversation state and context.
    
    Handles:
    - Conversation history tracking
    - Candidate information collection
    - Conversation stage management
    - Exit detection
    """
    
    def __init__(self):
        """Initialize conversation manager."""
        self.messages: List[Dict[str, str]] = []
        self.candidate_info = CandidateInfo()
        self.current_stage = STAGES["GREETING"]
        self.tech_questions: List[str] = []
        self.conversation_started = False
        logger.log_conversation("Conversation manager initialized")
    
    def add_message(self, role: str, content: str) -> None:
        """
        Add a message to conversation history.
        
        Args:
            role: 'user' or 'assistant'
            content: Message content
        """
        if role not in ["user", "assistant"]:
            raise ValueError(f"Invalid role: {role}. Must be 'user' or 'assistant'")
        
        self.messages.append({
            "role": role,
            "content": content,
            "timestamp": datetime.now().isoformat()
        })
        
        logger.log_conversation(f"{role.upper()}: {content[:100]}...")
    
    def get_conversation_history(self, include_timestamps: bool = False) -> List[Dict[str, str]]:
        """
        Get conversation history.
        
        Args:
            include_timestamps: Whether to include timestamps
            
        Returns:
            List of message dictionaries
        """
        if include_timestamps:
            return self.messages
        
        return [
            {"role": msg["role"], "content": msg["content"]}
            for msg in self.messages
        ]
    
    def check_exit_intent(self, user_message: str) -> bool:
        """
        Check if user wants to exit conversation.
        
        Args:
            user_message: User's message
            
        Returns:
            True if exit intent detected
        """
        message_lower = user_message.lower().strip()
        
        for keyword in EXIT_KEYWORDS:
            if keyword in message_lower:
                logger.log_conversation(f"Exit intent detected: {keyword}")
                return True
        
        return False
    
    def update_stage(self, new_stage: str) -> None:
        """
        Update conversation stage.
        
        Args:
            new_stage: New stage identifier
        """
        if new_stage not in STAGES.values():
            logger.warning(f"Invalid stage: {new_stage}")
            return
        
        old_stage = self.current_stage
        self.current_stage = new_stage
        logger.log_conversation(f"Stage transition: {old_stage} -> {new_stage}")
    
    def update_candidate_info(self, field: str, value: Any) -> None:
        """
        Update candidate information field.
        
        Args:
            field: Field name
            value: Field value
        """
        if hasattr(self.candidate_info, field):
            setattr(self.candidate_info, field, value)
            logger.log_conversation(f"Updated candidate info: {field}")
        else:
            logger.warning(f"Invalid candidate info field: {field}")
    
    def add_tech_stack(self, technologies: List[str]) -> None:
        """
        Add technologies to candidate's tech stack.
        
        Args:
            technologies: List of technology names
        """
        self.candidate_info.tech_stack.extend(technologies)
        logger.log_conversation(f"Added tech stack: {', '.join(technologies)}")
    
    def set_tech_questions(self, questions: List[str]) -> None:
        """
        Set technical questions.
        
        Args:
            questions: List of questions
        """
        self.tech_questions = questions
        logger.log_conversation(f"Set {len(questions)} technical questions")
    
    def save_conversation(self, filepath: Optional[Path] = None) -> None:
        """
        Save conversation to JSON file.
        
        Args:
            filepath: Optional custom filepath
        """
        if filepath is None:
            data_dir = Path("data/conversation_logs")
            data_dir.mkdir(parents=True, exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filepath = data_dir / f"conversation_{timestamp}.json"
        
        data = {
            "timestamp": datetime.now().isoformat(),
            "candidate_info": self.candidate_info.to_dict(),
            "tech_questions": self.tech_questions,
            "conversation_history": self.messages,
            "final_stage": self.current_stage
        }
        
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            logger.info(f"Conversation saved to {filepath}")
        except Exception as e:
            logger.error(f"Error saving conversation: {str(e)}", exc_info=True)
    
    def reset(self) -> None:
        """Reset conversation state."""
        logger.log_conversation("Resetting conversation state")
        self.messages.clear()
        self.candidate_info = CandidateInfo()
        self.current_stage = STAGES["GREETING"]
        self.tech_questions.clear()
        self.conversation_started = False
    
    def get_state_summary(self) -> Dict[str, Any]:
        """
        Get summary of current conversation state.
        
        Returns:
            Dictionary with state information
        """
        return {
            "stage": self.current_stage,
            "messages_count": len(self.messages),
            "candidate_info_complete": self.candidate_info.is_complete(),
            "tech_stack_declared": len(self.candidate_info.tech_stack) > 0,
            "questions_generated": len(self.tech_questions) > 0
        }
