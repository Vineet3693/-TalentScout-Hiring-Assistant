"""
TalentScout Hiring Assistant - Main Streamlit Application

An intelligent chatbot for initial candidate screening and technical assessment.
"""

import streamlit as st
import os
from pathlib import Path
from dotenv import load_dotenv

# Import services
from services.llm_service import LLMService
from services.conversation import ConversationManager, STAGES
from services.sentiment import SentimentAnalyzer

# Import utilities
from utils.validators import InputValidator
from utils.logger import logger
from utils.constants import SESSION_KEYS, EXIT_KEYWORDS

# Load environment variables
load_dotenv()


# Page configuration
st.set_page_config(
    page_title="TalentScout Hiring Assistant",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better UI
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .chat-message {
        padding: 1rem;
        border-radius: 0.5rem;
        margin-bottom: 1rem;
    }
    .user-message {
        background-color: #e3f2fd;
        border-left: 4px solid #1976d2;
    }
    .assistant-message {
        background-color: #f5f5f5;
        border-left: 4px solid #4caf50;
    }
    .info-box {
        background-color: #fff9c4;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #fbc02d;
        margin: 1rem 0;
    }
    .success-box {
        background-color: #c8e6c9;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #4caf50;
        margin: 1rem 0;
    }
    .stButton>button {
        width: 100%;
    }
</style>
""", unsafe_allow_html=True)


def initialize_session_state():
    """Initialize Streamlit session state."""
    if "initialized" not in st.session_state:
        st.session_state.initialized = True
        st.session_state.conversation_manager = ConversationManager()
        st.session_state.llm_service = None
        st.session_state.show_sentiment = False
        st.session_state.conversation_ended = False
        logger.info("Session state initialized")


def initialize_llm_service():
    """Initialize LLM service with error handling."""
    if st.session_state.llm_service is None:
        try:
            st.session_state.llm_service = LLMService()
            logger.info("LLM service initialized successfully")
            return True
        except Exception as e:
            st.error(f"❌ Failed to initialize LLM service: {str(e)}")
            st.info("💡 Make sure you have set GROQ_API_KEY in your .env file")
            logger.error(f"LLM service initialization failed: {str(e)}")
            return False
    return True


def display_header():
    """Display application header."""
    st.markdown('<div class="main-header">🎯 TalentScout Hiring Assistant</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Intelligent Candidate Screening Chatbot</div>', unsafe_allow_html=True)


def display_sidebar():
    """Display sidebar with information and controls."""
    with st.sidebar:
        st.header("ℹ️ About")
        st.markdown("""
        This chatbot assists in the initial screening of candidates by:
        
        - 📝 Collecting essential information
        - 💻 Gathering tech stack details
        - ❓ Generating relevant technical questions
        - 🎯 Maintaining professional conversation
        
        **How to use:**
        1. Start chatting with the assistant
        2. Answer the questions honestly
        3. Type 'bye' or 'quit' to end
        """)
        
        st.divider()
        
        # Conversation stats
        st.header("📊 Stats")
        manager = st.session_state.conversation_manager
        state = manager.get_state_summary()
        
        st.metric("Messages", state["messages_count"])
        st.metric("Stage", state["stage"].replace("_", " ").title())
        
        # Candidate info progress
        st.subheader("Progress")
        if state["candidate_info_complete"]:
            st.success("✅ Info collected")
        else:
            st.info("📝 Collecting info...")
        
        if state["tech_stack_declared"]:
            st.success("✅ Tech stack declared")
        
        if state["questions_generated"]:
            st.success("✅ Questions generated")
        
        st.divider()
        
        # Optional features
        st.header("🎛️ Features")
        st.session_state.show_sentiment = st.checkbox(
            "Show Sentiment Analysis",
            value=st.session_state.show_sentiment,
            help="Display emotional tone of your messages"
        )
        
        st.divider()
        
        # Reset button
        if st.button("🔄 Start New Conversation", type="secondary"):
            st.session_state.conversation_manager.reset()
            st.session_state.conversation_ended = False
            st.rerun()


def display_chat_history():
    """Display conversation history."""
    manager = st.session_state.conversation_manager
    
    for message in manager.messages:
        role = message["role"]
        content = message["content"]
        
        if role == "user":
            with st.chat_message("user", avatar="👤"):
                st.markdown(content)
                
                # Show sentiment if enabled
                if st.session_state.show_sentiment:
                    sentiment = SentimentAnalyzer.analyze(content)
                    label = SentimentAnalyzer.get_sentiment_label(sentiment["polarity"])
                    st.caption(f"Sentiment: {label}")
        else:
            with st.chat_message("assistant", avatar="🤖"):
                st.markdown(content)


def process_user_input(user_input: str):
    """
    Process user input and generate response.
    
    Args:
        user_input: User's message
    """
    manager = st.session_state.conversation_manager
    llm_service = st.session_state.llm_service
    
    # Add user message to history
    manager.add_message("user", user_input)
    
    # Check for exit intent
    if manager.check_exit_intent(user_input):
        farewell_message = """Thank you for your time! 🎉

Your information has been recorded and our recruitment team will review your profile shortly. 

Here's what happens next:
1. ✅ Our team will review your responses
2. 📧 You'll receive an email within 2-3 business days
3. 📞 If selected, we'll schedule a detailed interview

Best of luck with your application!

*Feel free to click "Start New Conversation" if you'd like to begin again.*
"""
        manager.add_message("assistant", farewell_message)
        st.session_state.conversation_ended = True
        
        # Save conversation
        manager.save_conversation()
        logger.log_conversation("Conversation ended by user")
        return
    
    # Check for frustration (bonus feature)
    if SentimentAnalyzer.detect_frustration(user_input):
        logger.warning("User frustration detected")
    
    # Generate response based on current stage
    try:
        current_stage = manager.current_stage
        
        if current_stage == STAGES["GREETING"] or not manager.conversation_started:
            # First interaction
            manager.conversation_started = True
            manager.update_stage(STAGES["INFO_COLLECTION"])
            
            response = llm_service.get_info_collection_response(
                manager.get_conversation_history(),
                user_input
            )
        
        elif current_stage == STAGES["INFO_COLLECTION"]:
            # Still collecting information
            response = llm_service.get_info_collection_response(
                manager.get_conversation_history(),
                user_input
            )
            
            # Check if we have enough info to move to tech stack
            # This would be enhanced with NLP parsing in production
            if manager.candidate_info.is_complete():
                manager.update_stage(STAGES["TECH_STACK"])
        
        elif current_stage == STAGES["TECH_STACK"]:
            # Collecting tech stack or generating questions
            response = llm_service.chat(
                manager.get_conversation_history(),
                user_input
            )
            
            # Check if tech stack was declared (simplified check)
            if len(manager.candidate_info.tech_stack) > 0 or len(user_input.split(",")) > 1:
                # Extract tech stack (simplified - in production use NLP)
                if "," in user_input or " and " in user_input.lower():
                    techs = [tech.strip() for tech in user_input.replace(" and ", ",").split(",")]
                    manager.add_tech_stack(techs)
                    
                    # Generate questions
                    try:
                        questions = llm_service.generate_tech_questions(
                            techs,
                            manager.candidate_info.experience_years or 3,
                            manager.candidate_info.desired_position or "Developer"
                        )
                        
                        manager.set_tech_questions(questions)
                        manager.update_stage(STAGES["QUESTIONS"])
                        
                        # Add questions to response
                        questions_text = "\n\n**Technical Questions:**\n\n"
                        for i, q in enumerate(questions, 1):
                            questions_text += f"{i}. {q}\n\n"
                        
                        response += questions_text
                        
                    except Exception as e:
                        logger.error(f"Error generating questions: {str(e)}")
                        response += "\n\nI'll prepare some technical questions for you shortly."
        
        elif current_stage == STAGES["QUESTIONS"]:
            # In technical questions phase
            response = llm_service.chat(
                manager.get_conversation_history(),
                user_input
            )
            
            # Could transition to completed stage
            if len(manager.messages) > 15:  # Simplified completion check
                manager.update_stage(STAGES["COMPLETED"])
        
        else:
            # Default response
            response = llm_service.chat(
                manager.get_conversation_history(),
                user_input
            )
        
        manager.add_message("assistant", response)
        
    except Exception as e:
        logger.error(f"Error processing user input: {str(e)}", exc_info=True)
        error_message = "I apologize, but I encountered an error. Could you please rephrase that?"
        manager.add_message("assistant", error_message)


def main():
    """Main application function."""
    # Initialize session
    initialize_session_state()
    
    # Display UI
    display_header()
    display_sidebar()
    
    # Initialize LLM service
    if not initialize_llm_service():
        st.stop()
    
    # Main chat container
    st.divider()
    
    # Display chat history
    display_chat_history()
    
    # Chat input (disabled if conversation ended)
    if not st.session_state.conversation_ended:
        # Initial greeting if first message
        manager = st.session_state.conversation_manager
        if len(manager.messages) == 0:
            try:
                greeting = st.session_state.llm_service.get_greeting()
                manager.add_message("assistant", greeting)
                manager.conversation_started = True
                st.rerun()
            except Exception as e:
                logger.error(f"Error generating greeting: {str(e)}")
                st.error("Failed to start conversation. Please check your API key.")
        
        # Chat input
        user_input = st.chat_input(
            "Type your message here... (or 'bye' to exit)",
            key="chat_input"
        )
        
        if user_input:
            with st.spinner("Thinking..."):
                process_user_input(user_input)
            st.rerun()
    
    else:
        st.info("💬 Conversation has ended. Click 'Start New Conversation' in the sidebar to begin again.")
        
        # Show summary
        manager = st.session_state.conversation_manager
        if manager.candidate_info.is_complete():
            with st.expander("📋 Your Information Summary"):
                info = manager.candidate_info
                col1, col2 = st.columns(2)
                
                with col1:
                    st.write(f"**Name:** {info.full_name}")
                    st.write(f"**Email:** {info.email}")
                    st.write(f"**Phone:** {info.phone}")
                
                with col2:
                    st.write(f"**Experience:** {info.experience_years} years")
                    st.write(f"**Position:** {info.desired_position}")
                    st.write(f"**Location:** {info.location}")
                
                if info.tech_stack:
                    st.write(f"**Tech Stack:** {', '.join(info.tech_stack)}")


if __name__ == "__main__":
    main()
