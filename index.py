# Intelligent AI Agent System
# Powered by LangChain, Google Gemini, and DuckDuckGo Search Integration

from gemini import GeminiAIEngine
from langchain_community.tools import DuckDuckGoSearchResults


def display_section(title: str):
    """Display a formatted section header."""
    separator = "=" * 60
    print(f"\n{separator}")
    print(f"  {title}")
    print(f"{separator}\n")


def main():
    """Main execution flow of the AI agent system."""
    
    # Initialize AI Engine
    ai_engine = GeminiAIEngine()
    search_tool = DuckDuckGoSearchResults()
    
    display_section("TEST 1: Geographic Information Query")
    
    # Query 1: Location-based question
    query1 = "In which province of Spain is Paterna located?"
    print(f"User Query: {query1}\n")
    answer1 = ai_engine.query(query1)
    print(f"AI Response:\n{answer1}\n")
    
    # Query 2: Current sports information requiring web search
    display_section("TEST 2: Recent Sports News Query")
    
    query2 = "What football team won La Liga in 2025?"
    print(f"User Query: {query2}\n")
    print("[PROCESS] Searching for latest sports information...\n")
    
    search_results = search_tool.run(query2)
    
    contextual_query = (
        f"Based on these search results:\n{search_results}\n\n"
        f"Answer: {query2}"
    )
    
    answer2 = ai_engine.query(contextual_query)
    print(f"AI Response:\n{answer2}\n")
    
    # Display conversation summary
    display_section("CONVERSATION SUMMARY")
    print(f"Total interactions: {len(ai_engine.get_history())}")
    print(f"Conversation log saved in memory.\n")


if __name__ == "__main__":
    main()