# 🏗️ System Architecture

## Overview

The TalentScout Hiring Assistant is built with a **modular, service-oriented architecture** that separates concerns into distinct layers for maintainability, testability, and scalability.

---

## 🎯 Design Principles

1. **Separation of Concerns**: UI, business logic, and utilities are clearly separated
2. **Single Responsibility**: Each module has one clear purpose
3. **Dependency Injection**: Services are initialized and passed where needed
4. **Stateful Conversation**: Session state managed explicitly for multi-turn interactions
5. **Privacy by Design**: PII masking integrated at logging level

---

## 📊 System Architecture Diagram

```mermaid
graph TB
    subgraph "Presentation Layer"
        A[Streamlit UI<br/>app.py]
    end
    
    subgraph "Service Layer"
        B[LLM Service<br/>llm_service.py]
        C[Conversation Manager<br/>conversation.py]
        D[Sentiment Analyzer<br/>sentiment.py]
    end
    
    subgraph "Utility Layer"
        E[Validators<br/>validators.py]
        F[Logger<br/>logger.py]
        G[Constants<br/>constants.py]
    end
    
    subgraph "Data Layer"
        H[Prompt Templates<br/>prompts/*.txt]
        I[Conversation Logs<br/>data/conversation_logs/]
        J[Question Templates<br/>data/tech_stack_questions.json]
    end
    
    subgraph "External Services"
        K[Groq API<br/>Llama 3.3 70B]
    end
    
    A --> B
    A --> C
    A --> D
    A --> E
    
    B --> K
    B --> H
    B --> F
    
    C --> F
    C --> G
    C --> I
    
    E --> F
    
    style A fill:#e3f2fd
    style B fill:#fff9c4
    style C fill:#fff9c4
    style D fill:#fff9c4
    style E fill:#c8e6c9
    style F fill:#c8e6c9
    style G fill:#c8e6c9
    style K fill:#ffccbc
```

---

## 🔄 Conversation Flow State Machine

```mermaid
stateDiagram-v2
    [*] --> Greeting
    
    Greeting --> InfoCollection: User responds
    
    InfoCollection --> InfoCollection: Collecting fields
    InfoCollection --> TechStack: All info complete
    
    TechStack --> Questions: Tech stack declared
    
    Questions --> Questions: Answering questions
    Questions --> Completed: All questions answered
    
    Completed --> [*]: User says goodbye
    
    InfoCollection --> [*]: User exits
    TechStack --> [*]: User exits
    Questions --> [*]: User exits
```

### Stage Descriptions

| Stage | Purpose | Transitions To |
|-------|---------|----------------|
| **Greeting** | Welcome user, explain purpose | Info Collection |
| **Info Collection** | Gather name, email, phone, experience, position, location | Tech Stack |
| **Tech Stack** | Collect technologies, frameworks, tools | Questions |
| **Questions** | Present and discuss technical questions | Completed |
| **Completed** | Wrap up, explain next steps | End |

---

## 🧩 Component Details

### 1. Presentation Layer

#### **app.py** - Main Streamlit Application

**Responsibilities:**
- Rendering the chat UI
- Managing session state (Streamlit's `st.session_state`)
- Coordinating between services
- Handling user input/output

**Key Functions:**
- `initialize_session_state()`: Set up conversation manager and services
- `display_chat_history()`: Render conversation messages
- `process_user_input()`: Route input to appropriate handlers
- `display_sidebar()`: Show stats and controls

**Session State Management:**
```python
st.session_state = {
    "conversation_manager": ConversationManager(),
    "llm_service": LLMService(),
    "show_sentiment": False,
    "conversation_ended": False
}
```

---

### 2. Service Layer

#### **services/llm_service.py** - LLM Integration

**Responsibilities:**
- Groq API communication
- Prompt template loading
- Response generation
- Technical question generation

**Key Methods:**
```python
class LLMService:
    def __init__()                    # Initialize Groq client
    def _load_prompt(filename)        # Load prompt templates
    def generate_response(messages)   # General LLM call
    def get_greeting()                # Generate welcome message
    def get_info_collection_response() # Info gathering responses
    def generate_tech_questions()     # Create technical questions
    def chat()                        # General conversation
```

**Prompt Loading Strategy:**
- Prompts stored as `.txt` files for easy editing
- Loaded once at initialization
- No restart needed for prompt changes (in production, use hot-reloading)

**Error Handling:**
- API key validation on startup
- Retry logic for transient failures
- Fallback messages for errors

#### **services/conversation.py** - State Management

**Responsibilities:**
- Tracking conversation history
- Managing candidate information
- Stage transitions
- Exit detection
- Conversation persistence

**Data Structures:**
```python
@dataclass
class CandidateInfo:
    full_name: str
    email: str
    phone: str
    experience_years: int
    desired_position: str
    location: str
    tech_stack: List[str]
```

**Key Methods:**
```python
class ConversationManager:
    def add_message(role, content)     # Add to history
    def check_exit_intent(message)     # Detect exit keywords
    def update_stage(new_stage)        # Transition stages
    def update_candidate_info()        # Update fields
    def save_conversation()            # Persist to JSON
    def reset()                        # Start new conversation
```

**Exit Detection:**
- Keyword matching: "bye", "quit", "exit", "goodbye"
- Case-insensitive
- Logged for analytics

#### **services/sentiment.py** - Emotion Analysis (Bonus)

**Responsibilities:**
- Analyze message sentiment
- Detect frustration
- Provide insights to improve UX

**Sentiment Scores:**
- **Polarity**: -1 (negative) to +1 (positive)
- **Subjectivity**: 0 (objective) to 1 (subjective)

**Use Cases:**
- Show sentiment label to user (if enabled)
- Detect frustration to adjust assistant tone
- Analytics for conversation quality

---

### 3. Utility Layer

#### **utils/validators.py** - Input Validation

**Validators:**

| Validator | Purpose | Returns |
|-----------|---------|---------|
| `validate_email()` | RFC-compliant email check | `(is_valid, error_msg)` |
| `validate_phone()` | International phone format | `(is_valid, error_msg)` |
| `validate_experience()` | Numeric, 0-50 years | `(is_valid, error_msg, value)` |
| `validate_name()` | Min 2 chars, contains letters | `(is_valid, error_msg)` |

**Example:**
```python
is_valid, error = InputValidator.validate_email("test@example.com")
if not is_valid:
    print(error)  # "Invalid email format..."
```

#### **utils/logger.py** - Privacy-Compliant Logging

**Features:**
- **PII Masking**: Automatically redacts emails and phone numbers
- **Multiple Outputs**: Console (colored) + files
- **Separate Logs**: `app.log`, `error.log`, `conversation.log`
- **Levels**: DEBUG, INFO, WARNING, ERROR, CRITICAL

**Log Handlers:**
1. **Console**: Colored output for development
2. **App Log**: All events
3. **Error Log**: Errors only
4. **Conversation Log**: Conversation events only

**PII Masking:**
```python
Input:  "User email: john@example.com"
Output: "User email: [EMAIL_REDACTED]"
```

#### **utils/constants.py** - Configuration

**Contents:**
- Exit keywords list
- Session state keys
- Conversation stage identifiers
- Tech stack categories
- LLM configuration (temperature, max tokens)

---

### 4. Data Layer

#### **prompts/*.txt** - LLM Prompt Templates

**Files:**
1. **system_prompt.txt**: Role definition, behavior guidelines, constraints
2. **info_gathering.txt**: Information collection strategy
3. **tech_questions.txt**: Question generation guidelines

**Benefits of .txt files:**
- Easy to edit without code changes
- Non-developers can iterate on prompts
- Version control tracks prompt evolution
- Can be hot-reloaded in production

#### **data/conversation_logs/** - Persistence

**Saved Information:**
```json
{
  "timestamp": "2025-12-24T16:00:00",
  "candidate_info": { ... },
  "tech_questions": [ ... ],
  "conversation_history": [ ... ],
  "final_stage": "completed"
}
```

**Privacy:**
- Anonymized before storage
- PII masked in logs
- Stored locally (not sent externally)

#### **data/tech_stack_questions.json** - Question Templates

Pre-defined questions by:
- Technology (Python, React, Django, etc.)
- Experience level (Junior, Mid, Senior)

Used as fallback if LLM generation fails.

---

## 🔐 Security Architecture

### 1. API Key Management
- Stored in `.env` file (gitignored)
- Never hardcoded in source
- Validated on startup

### 2. PII Protection
- Email/phone masked in logs
- Conversations anonymized before storage
- No sensitive data in error messages

### 3. Input Sanitization
- All user inputs validated
- Email format checked
- Phone numbers parsed
- Experience range limited

### 4. Error Handling
- No stack traces shown to users
- Detailed errors logged securely
- Graceful fallbacks for API failures

---

## 📈 Scalability Considerations

### Current Architecture
- **Single-user**: One conversation per session
- **Stateful**: Uses Streamlit session state
- **Local storage**: Conversations saved to disk

### Production Enhancements

1. **Database Integration**
   ```python
   # Replace file-based storage
   conversation_manager.save_to_database(postgres_conn)
   ```

2. **Multi-user Support**
   ```python
   # Add user authentication
   user_id = auth_service.get_current_user()
   conversation_manager = ConversationManager(user_id)
   ```

3. **Async LLM Calls**
   ```python
   # Non-blocking API calls
   response = await llm_service.generate_response_async(messages)
   ```

4. **Caching**
   ```python
   # Cache common questions
   @lru_cache(maxsize=100)
   def generate_questions(tech_stack, experience):
       ...
   ```

5. **Load Balancing**
   - Deploy multiple Streamlit instances
   - Use Redis for shared session state
   - Queue system for LLM requests

---

## 🧪 Testing Architecture

### Test Coverage

| Component | Tests | Coverage |
|-----------|-------|----------|
| Validators | `test_validators.py` | Email, phone, name, experience |
| Conversation Manager | `test_conversation.py` | State, stages, exit detection |
| LLM Service | `test_llm_service.py` | Prompt loading, initialization |

### Test Strategy
1. **Unit Tests**: Individual function testing
2. **Integration Tests**: Component interaction
3. **Mocking**: Mock Groq API for offline testing

---

## 🎯 Design Decisions

### Why Streamlit?
- ✅ Rapid prototyping
- ✅ Built-in chat UI components
- ✅ Session state management
- ✅ Easy deployment

### Why Groq?
- ✅ Fast inference (low latency)
- ✅ Good free tier
- ✅ Llama 3.3 70B is capable
- ✅ Simple API

### Why Text File Prompts?
- ✅ Easy iteration
- ✅ Non-developer can edit
- ✅ Version control friendly
- ✅ No code changes needed

### Why Separate Conversation Manager?
- ✅ Clear responsibility
- ✅ Testable independently
- ✅ Reusable in other UIs
- ✅ State management centralized

---

## 🔄 Data Flow Example

### Scenario: User provides email

```mermaid
sequenceDiagram
    participant User
    participant UI as Streamlit UI
    participant CM as Conversation Manager
    participant Val as Validator
    participant LLM as LLM Service
    participant Groq as Groq API
    participant Log as Logger
    
    User->>UI: "john@example.com"
    UI->>CM: add_message("user", email)
    UI->>Val: validate_email(email)
    Val->>Log: log("Email validation: ...")
    Val-->>UI: (True, None)
    UI->>LLM: get_info_collection_response(history)
    LLM->>Groq: chat.completions.create()
    Groq-->>LLM: "Great! What's your phone..."
    LLM->>Log: log("LLM response generated")
    LLM-->>UI: response
    UI->>CM: add_message("assistant", response)
    CM->>Log: log_conversation("Added assistant message")
    UI->>User: Display response
```

---

## 📊 Performance Considerations

### Response Time Breakdown

| Component | Typical Time |
|-----------|--------------|
| User Input Processing | < 10ms |
| Validation | < 50ms |
| Groq API Call | 500-2000ms |
| UI Rendering | < 100ms |
| **Total** | **~1-2 seconds** |

### Optimization Opportunities

1. **Prompt Caching**: Cache common prompts
2. **Streaming Responses**: Show text as it generates
3. **Async Processing**: Don't block on API calls
4. **Question Pre-generation**: Generate questions before showing them

---

**This architecture balances simplicity, maintainability, and functionality for an effective candidate screening solution.**
