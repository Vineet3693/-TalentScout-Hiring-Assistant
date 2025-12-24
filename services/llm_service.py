"""
LLM Service wrapper for Groq API.

Handles all interactions with the Groq LLM including prompt management,
response generation, and error handling.
"""

import os
from typing import List, Dict, Optional
from pathlib import Path
from groq import Groq
from dotenv import load_dotenv
from utils.logger import logger
from utils.constants import DEFAULT_TEMPERATURE, MAX_TOKENS

# Load environment variables
load_dotenv()


class LLMService:
    """
    Service for interacting with Groq LLM.
    
    Handles prompt loading, message formatting, and API calls.
    """
    
    def __init__(self):
        """Initialize Groq client and load prompts."""
        self.api_key = os.getenv("GROQ_API_KEY")
        if not self.api_key:
            logger.error("GROQ_API_KEY not found in environment variables")
            raise ValueError("GROQ_API_KEY not found in environment variables. Please check your .env file.")
        
        self.model = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
        self.client = Groq(api_key=self.api_key)
        self.prompts_dir = Path("prompts")
        
        # Load prompt templates
        self.system_prompt = self._load_prompt("system_prompt.txt")
        self.info_gathering_prompt = self._load_prompt("info_gathering.txt")
        self.tech_questions_prompt = self._load_prompt("tech_questions.txt")
        
        logger.info(f"LLM Service initialized with model: {self.model}")
    
    def _load_prompt(self, filename: str) -> str:
        """
        Load prompt from file.
        
        Args:
            filename: Name of the prompt file
            
        Returns:
            Prompt content as string
        """
        prompt_path = self.prompts_dir / filename
        try:
            with open(prompt_path, 'r', encoding='utf-8') as f:
                content = f.read().strip()
            logger.debug(f"Loaded prompt from {filename}")
            return content
        except FileNotFoundError:
            logger.error(f"Prompt file not found: {filename}")
            raise FileNotFoundError(f"Prompt file not found: {prompt_path}")
    
    def generate_response(
        self,
        messages: List[Dict[str, str]],
        temperature: float = DEFAULT_TEMPERATURE,
        max_tokens: int = MAX_TOKENS
    ) -> str:
        """
        Generate response from Groq LLM.
        
        Args:
            messages: List of message dictionaries with 'role' and 'content'
            temperature: Sampling temperature (0-2)
            max_tokens: Maximum tokens in response
            
        Returns:
            Generated response text
        """
        try:
            logger.debug(f"Sending request to Groq API with {len(messages)} messages")
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens
            )
            
            content = response.choices[0].message.content
            logger.info(f"Received response from Groq API ({len(content)} chars)")
            
            return content
            
        except Exception as e:
            logger.error(f"Groq API error: {str(e)}", exc_info=True)
            raise Exception(f"Error generating response: {str(e)}")
    
    def get_greeting(self) -> str:
        """
        Generate initial greeting message.
        
        Returns:
            Greeting message
        """
        messages = [
            {"role": "system", "content": self.system_prompt},
            {"role": "user", "content": "Start the conversation with a greeting."}
        ]
        
        return self.generate_response(messages)
    
    def get_info_collection_response(
        self,
        conversation_history: List[Dict[str, str]],
        user_message: str
    ) -> str:
        """
        Generate response for information collection stage.
        
        Args:
            conversation_history: Previous messages
            user_message: Latest user message
            
        Returns:
            Assistant response
        """
        messages = [
            {"role": "system", "content": self.system_prompt},
            {"role": "system", "content": self.info_gathering_prompt}
        ] + conversation_history + [
            {"role": "user", "content": user_message}
        ]
        
        return self.generate_response(messages)
    
    def generate_tech_questions(
        self,
        tech_stack: List[str],
        experience_years: int,
        desired_position: str
    ) -> List[str]:
        """
        Generate technical questions based on candidate's tech stack.
        
        Args:
            tech_stack: List of technologies
            experience_years: Years of experience
            desired_position: Desired job position
            
        Returns:
            List of technical questions
        """
        tech_list = ", ".join(tech_stack)
        
        prompt = f"""Based on the following candidate information:
- Tech Stack: {tech_list}
- Experience: {experience_years} years
- Desired Position: {desired_position}

{self.tech_questions_prompt}

Generate exactly 5 technical questions. Return ONLY the questions, numbered 1-5, one per line."""
        
        messages = [
            {"role": "system", "content": self.system_prompt},
            {"role": "user", "content": prompt}
        ]
        
        response = self.generate_response(messages, temperature=0.8)
        
        # Parse questions from response
        questions = []
        for line in response.split('\n'):
            line = line.strip()
            if line and (line[0].isdigit() or line.startswith('-') or line.startswith('•')):
                # Remove numbering
                question = re.sub(r'^[\d\-•.]+\s*', '', line).strip()
                if question:
                    questions.append(question)
        
        logger.info(f"Generated {len(questions)} technical questions")
        return questions[:5]  # Ensure max 5 questions
    
    def chat(
        self,
        conversation_history: List[Dict[str, str]],
        user_message: str
    ) -> str:
        """
        General chat with context.
        
        Args:
            conversation_history: Previous messages
            user_message: Latest user message
            
        Returns:
            Assistant response
        """
        messages = [
            {"role": "system", "content": self.system_prompt}
        ] + conversation_history + [
            {"role": "user", "content": user_message}
        ]
        
        return self.generate_response(messages)


# Import re for question parsing
import re
