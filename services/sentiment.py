"""
Sentiment Analysis Service (Optional Bonus Feature).

Analyzes candidate emotions and sentiment during the conversation.
"""

from typing import Dict, Optional
from textblob import TextBlob
from utils.logger import logger


class SentimentAnalyzer:
    """
    Analyzes sentiment of user messages.
    
    This is an optional bonus feature to demonstrate advanced capabilities.
    """
    
    @staticmethod
    def analyze(text: str) -> Dict[str, float]:
        """
        Analyze sentiment of text.
        
        Args:
            text: Text to analyze
            
        Returns:
            Dictionary with polarity (-1 to 1) and subjectivity (0 to 1)
        """
        try:
            blob = TextBlob(text)
            sentiment = {
                "polarity": blob.sentiment.polarity,
                "subjectivity": blob.sentiment.subjectivity
            }
            logger.debug(f"Sentiment analysis: {sentiment}")
            return sentiment
        except Exception as e:
            logger.error(f"Sentiment analysis error: {str(e)}")
            return {"polarity": 0.0, "subjectivity": 0.0}
    
    @staticmethod
    def get_sentiment_label(polarity: float) -> str:
        """
        Get sentiment label from polarity score.
        
        Args:
            polarity: Polarity score (-1 to 1)
            
        Returns:
            Sentiment label
        """
        if polarity > 0.3:
            return "Positive 😊"
        elif polarity < -0.3:
            return "Negative 😟"
        else:
            return "Neutral 😐"
    
    @staticmethod
    def detect_frustration(text: str) -> bool:
        """
        Detect if candidate might be frustrated.
        
        Args:
            text: User message
            
        Returns:
            True if frustration detected
        """
        frustration_keywords = [
            "confused", "don't understand", "unclear",
            "frustrated", "difficult", "complicated"
        ]
        
        text_lower = text.lower()
        for keyword in frustration_keywords:
            if keyword in text_lower:
                logger.warning(f"Frustration detected: {keyword}")
                return True
        
        sentiment = SentimentAnalyzer.analyze(text)
        if sentiment["polarity"] < -0.5:
            logger.warning("Frustration detected via sentiment analysis")
            return True
        
        return False
