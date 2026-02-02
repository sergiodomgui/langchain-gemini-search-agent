# Google Gemini AI Integration with LangChain
# Custom implementation for AI-powered applications

import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate


class GeminiAIEngine:
    """Custom AI engine powered by Google Gemini with LangChain integration."""
    
    def __init__(self):
        """Initialize the AI engine with API configuration."""
        self._load_config()
        self.chat_model = self._setup_model()
        self.conversation_history = []

    def _load_config(self):
        """Load configuration from environment variables."""
        load_dotenv()
        print("[CONFIG] Initializing environment configuration...")
        
        self.api_key = os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError(
                "[ERROR] API key not found. "
                "Please configure GEMINI_API_KEY in .env file."
            )
        
        print("[SUCCESS] Configuration loaded successfully.")

    def _setup_model(self):
        """Configure and instantiate the Gemini model."""
        print("[SYSTEM] Setting up AI model...")
        model = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            api_key=self.api_key,
            temperature=0.7
        )
        print("[SUCCESS] AI model ready for inference.")
        return model

    def query(self, question: str) -> str:
        """Send a query to the AI engine and get response."""
        self.conversation_history.append({"role": "user", "content": question})
        response = self.chat_model.invoke(question)
        self.conversation_history.append({"role": "assistant", "content": response.content})
        return response.content

    def process_with_context(self, question: str, context: str) -> str:
        """Process a question with additional context information."""
        prompt = f"Context Information:\n{context}\n\nQuestion: {question}"
        return self.query(prompt)

    def get_history(self) -> list:
        """Retrieve conversation history."""
        return self.conversation_history

    def clear_history(self):
        """Clear conversation history."""
        self.conversation_history = []