# 🎯 TalentScout Hiring Assistant

An intelligent AI-powered chatbot for initial candidate screening and technical assessment, built with Streamlit and Groq LLM.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.29.0-red.svg)
![Groq](https://img.shields.io/badge/LLM-Groq-orange.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

---

## 🎯 Overview

TalentScout Hiring Assistant is an intelligent conversational AI that helps recruitment teams conduct initial candidate screenings efficiently. The chatbot:

✅ Collects essential candidate information  
✅ Gathers technical skills and tech stack details  
✅ Generates personalized technical questions based on declared technologies  
✅ Maintains context-aware, professional conversations  
✅ Implements privacy-compliant data handling  

---

## ✨ Features

### Core Features
- **Intelligent Information Gathering**: Systematically collects name, email, phone, experience, position, and location
- **Tech Stack Assessment**: Identifies candidate's programming languages, frameworks, and tools
- **Dynamic Question Generation**: Creates 3-5 relevant technical questions based on tech stack and experience level
- **Context Management**: Maintains conversation flow and remembers previous interactions
- **Exit Detection**: Gracefully handles conversation termination with keywords like "bye", "quit", "exit"

### Bonus Features
- **Sentiment Analysis**: Real-time emotional tone detection (optional)
- **Frustration Detection**: Identifies when candidates might be confused
- **Conversation Logging**: Privacy-compliant storage of anonymized conversations
- **Progress Tracking**: Visual indicators of screening completion

### Technical Excellence
- **PII Masking**: Automatically redacts sensitive information in logs
- **Input Validation**: Email, phone, and data format verification
- **Error Handling**: Graceful fallbacks for API failures
- **Comprehensive Tests**: Unit tests for all core components

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Groq API key ([Get one here](https://console.groq.com))
- pip package manager

### Installation

1. **Clone or download the repository**
   ```bash
   cd talentscout-hiring-assistant
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # Mac/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   
   Create a `.env` file in the project root:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   GROQ_MODEL=llama-3.3-70b-versatile
   ```
   
   Or copy from the example:
   ```bash
   cp .env.example .env
   # Then edit .env with your API key
   ```

5. **Run the application**
   ```bash
   streamlit run app.py
   ```

6. **Open your browser**
   
   The app will automatically open at `http://localhost:8501`

---

## 💻 Usage Guide

### Starting a Conversation

1. Open the application in your browser
2. The chatbot will greet you automatically
3. Answer the questions naturally as they come

### Sample Conversation Flow

```
🤖 Assistant: Hello! I'm the TalentScout Hiring Assistant. I'll help with 
              your initial screening today. May I have your full name?

👤 You: John Doe

🤖 Assistant: Nice to meet you, John! What's the best email to reach you?

👤 You: john.doe@example.com

🤖 Assistant: Great! And your phone number?

👤 You: +1-555-0123

... (continues with experience, position, location, tech stack)

🤖 Assistant: Based on your tech stack (Python, Django, React), here are 
              some technical questions:
              
              1. How would you optimize database queries in Django?
              2. Explain React's virtual DOM and reconciliation...
```

### Ending a Conversation

Type any of these keywords:
- `bye`
- `goodbye`
- `quit`
- `exit`
- `done`

---

## 🏗️ Architecture

### High-Level System Design

```mermaid
graph TB
    A[User] -->|Chat Input| B[Streamlit UI]
    B --> C[Conversation Manager]
    C --> D[LLM Service]
    D -->|Groq API| E[Llama 3.3 70B]
    C --> F[Validators]
    C --> G[Sentiment Analyzer]
    D --> H[Prompt Templates]
    C -->|Save| I[Conversation Logs]
    F --> J[Logger with PII Masking]
```

### Component Breakdown

| Component | Responsibility |
|-----------|----------------|
| **app.py** | Streamlit UI and main application logic |
| **services/llm_service.py** | Groq API wrapper and prompt management |
| **services/conversation.py** | State management and conversation flow |
| **services/sentiment.py** | Emotional tone analysis (bonus) |
| **utils/validators.py** | Input validation (email, phone, etc.) |
| **utils/logger.py** | PII-masked logging system |
| **utils/constants.py** | Configuration and constants |
| **prompts/*.txt** | LLM prompt templates |

### Data Flow

1. **User Input** → Streamlit chat interface
2. **Validation** → Email/phone/experience validators
3. **Context Management** → Conversation manager tracks state
4. **LLM Processing** → Groq API generates responses
5. **Response** → Displayed in chat, logged with PII masking

---

## 🔧 Technical Details

### Tech Stack

- **Frontend**: Streamlit 1.29.0
- **LLM**: Groq API with Llama 3.3 70B Versatile
- **Language**: Python 3.8+
- **Testing**: pytest
- **Dependencies**:
  - `groq` - LLM API client
  - `python-dotenv` - Environment variable management
  - `phonenumbers` - Phone validation
  - `email-validator` - Email validation
  - `textblob` - Sentiment analysis
  - `colorama` - Colored terminal output

### Prompt Engineering

See [PROMPT_DESIGN.md](PROMPT_DESIGN.md) for detailed explanation of prompt strategies.

**Key Prompts:**
1. **System Prompt** (`prompts/system_prompt.txt`): Defines chatbot role, behavior, and constraints
2. **Info Gathering** (`prompts/info_gathering.txt`): Guides systematic information collection
3. **Tech Questions** (`prompts/tech_questions.txt`): Templates for generating relevant questions

### LLM Configuration

```python
Model: llama-3.3-70b-versatile
Temperature: 0.7 (default)
Max Tokens: 1024
```

---

## 🧪 Testing

### Run All Tests

```bash
pytest tests/ -v
```

### Run Specific Test Files

```bash
# Test validators
pytest tests/test_validators.py -v

# Test conversation manager
pytest tests/test_conversation.py -v

# Test LLM service
pytest tests/test_llm_service.py -v
```

### Test Coverage

Current test coverage includes:
- ✅ Input validation (email, phone, name, experience)
- ✅ Conversation state management
- ✅ Prompt file loading
- ✅ Exit detection
- ✅ Candidate info completion checks

---

## 📦 Deployment

### Local Deployment

Already covered in [Quick Start](#-quick-start).

### Cloud Deployment (Streamlit Cloud)

1. **Push to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin <your-repo-url>
   git push -u origin main
   ```

2. **Deploy on Streamlit Cloud**
   - Visit [share.streamlit.io](https://share.streamlit.io)
   - Connect your GitHub repository
   - Set `GROQ_API_KEY` in Secrets
   - Deploy!

3. **Configure Secrets** (in Streamlit Cloud dashboard)
   ```toml
   GROQ_API_KEY = "your_actual_api_key"
   GROQ_MODEL = "llama-3.3-70b-versatile"
   ```

---

## 🔒 Privacy & Security

### GDPR Compliance

- ✅ **PII Masking**: Email and phone numbers are automatically redacted in logs
- ✅ **Data Minimization**: Only collects necessary information
- ✅ **Secure Storage**: Conversations saved with anonymization
- ✅ **No Sensitive Data**: Never asks for SSN, passwords, or financial info
- ✅ **User Control**: Easy conversation reset and exit

### Logging Strategy

All logs implement PII masking:
```
❌ Before: User email: john@example.com
✅ After:  User email: [EMAIL_REDACTED]
```

---

## 🐛 Troubleshooting

### Common Issues

#### 1. **"GROQ_API_KEY not found"**

**Solution**: Create a `.env` file with your API key:
```env
GROQ_API_KEY=your_key_here
```

#### 2. **"Module not found" errors**

**Solution**: Install dependencies:
```bash
pip install -r requirements.txt
```

#### 3. **Chatbot not responding**

**Solutions**:
- Check your internet connection
- Verify API key isvalid
- Check Groq API status
- Review logs in `logs/error.log`

#### 4. **Validation errors**

**Solution**: Ensure inputs follow formats:
- Email: `user@domain.com`
- Phone: `+1-555-0123` or `5550123456`
- Experience: Numeric value (0-50)

---

## 📁 Project Structure

```
talentscout-hiring-assistant/
├── app.py                      # Main Streamlit application
├── requirements.txt            # Python dependencies
├── .env.example                # Environment variables template
├── .env                        # Your API keys (gitignored)
├── .gitignore                  # Git ignore rules
│
├── prompts/                    # LLM prompt templates
│   ├── system_prompt.txt       # Chatbot behavior definition
│   ├── info_gathering.txt      # Information collection prompts
│   └── tech_questions.txt      # Question generation prompts
│
├── services/                   # Business logic
│   ├── llm_service.py          # Groq API wrapper
│   ├── conversation.py         # State management
│   └── sentiment.py            # Sentiment analysis (bonus)
│
├── utils/                      # Utilities
│   ├── validators.py           # Input validation
│   ├── logger.py               # PII-masked logging
│   └── constants.py            # Configuration constants
│
├── data/                       # Data files
│   ├── sample_candidate.json   # Example data
│   ├── tech_stack_questions.json
│   └── conversation_logs/      # Saved conversations
│
├── tests/                      # Unit tests
│   ├── test_validators.py
│   ├── test_conversation.py
│   └── test_llm_service.py
│
├── logs/                       # Application logs
│   ├── app.log
│   ├── conversation.log
│   └── error.log
│
└── docs/                       # Documentation
    ├── README.md               # This file
    ├── ARCHITECTURE.md         # System design
    ├── PROMPT_DESIGN.md        # Prompt engineering
    └── CHALLENGES.md           # Development challenges
```

---

## 📚 Further Documentation

- **[ARCHITECTURE.md](ARCHITECTURE.md)**: Detailed system design and component interactions
- **[PROMPT_DESIGN.md](PROMPT_DESIGN.md)**: Prompt engineering strategies and iterations
- **[CHALLENGES.md](CHALLENGES.md)**: Problems faced and solutions implemented

---

## 🎓 Learning Outcomes

This project demonstrates:

1. **LLM Integration**: Effective use of Groq API with Llama models
2. **Prompt Engineering**: Crafting prompts for specific tasks and behaviors
3. **State Management**: Maintaining conversation context across interactions
4. **Input Validation**: Ensuring data quality and format compliance
5. **Privacy Compliance**: PII masking and secure data handling
6. **User Experience**: Intuitive chat interface with progress indicators
7. **Testing**: Comprehensive unit test coverage
8. **Documentation**: Clear, thorough project documentation

---

## 📝 License

MIT License - feel free to use this project for learning and development.

---

## 🙏 Acknowledgments

- **Groq**: For providing fast LLM inference API
- **Streamlit**: For the excellent UI framework
- **TalentScout**: Fictional recruitment agency for this assignment

---

## 📞 Support

For issues or questions:
1. Check the [Troubleshooting](#-troubleshooting) section
2. Review logs in `logs/` directory
3. Open an issue on GitHub

---

**Built with ❤️ for TalentScout Recruitment Assignment**
