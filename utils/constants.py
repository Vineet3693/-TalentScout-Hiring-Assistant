"""
Constants and configuration values for TalentScout Hiring Assistant.

This module contains all constant values used throughout the application
including exit keywords, session keys, and tech stack mappings.
"""

# Exit keywords that trigger conversation end
EXIT_KEYWORDS = [
    "bye", "goodbye", "exit", "quit", "stop", "end", 
    "no thanks", "that's all", "done", "finish"
]

# Session state keys
SESSION_KEYS = {
    "CONVERSATION_STARTED": "conversation_started",
    "CANDIDATE_INFO": "candidate_info",
    "TECH_STACK": "tech_stack",
    "QUESTIONS_ASKED": "questions_asked",
    "MESSAGES": "messages",
    "CURRENT_STAGE": "current_stage"
}

# Conversation stages
STAGES = {
    "GREETING": "greeting",
    "INFO_COLLECTION": "info_collection",
    "TECH_STACK": "tech_stack_declaration",
    "QUESTIONS": "technical_questions",
    "COMPLETED": "completed"
}

# Required candidate information fields
REQUIRED_INFO = [
    "full_name",
    "email",
    "phone",
    "experience_years",
    "desired_position",
    "location"
]

# Tech stack categories for better question generation
TECH_CATEGORIES = {
    "languages": ["Python", "JavaScript", "Java", "C++", "C#", "Go", "Rust", "TypeScript", "Ruby", "PHP"],
    "frontend": ["React", "Vue", "Angular", "Svelte", "Next.js", "Nuxt.js"],
    "backend": ["Django", "Flask", "FastAPI", "Express", "Spring Boot", "Rails", "Laravel"],
    "databases": ["PostgreSQL", "MySQL", "MongoDB", "Redis", "SQLite", "Cassandra"],
    "devops": ["Docker", "Kubernetes", "AWS", "GCP", "Azure", "CI/CD", "Terraform"],
    "mobile": ["React Native", "Flutter", "Swift", "Kotlin", "Xamarin"]
}

# LLM Configuration
DEFAULT_TEMPERATURE = 0.7
MAX_TOKENS = 1024
