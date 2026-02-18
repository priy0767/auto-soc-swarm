import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from pydantic import BaseModel, Field

# 1. Load Environment Variables
load_dotenv()

# 2. Define the Output Structure (What we want the AI to return)
class LogAnalysis(BaseModel):
    is_suspicious: bool = Field(description="True if the log indicates a potential attack, False otherwise")
    risk_score: int = Field(description="A score from 0 (safe) to 100 (critical)")
    attack_type: str = Field(description="The type of attack (e.g., SQL Injection, Brute Force, DDoS, None)")
    reasoning: str = Field(description="Brief explanation of why you flagged this.")

# 3. Initialize the Brain (Google Gemini 1.5 Flash - Fast & Free)
llm = ChatGoogleGenerativeAI(
    model="gemini-flash-latest",  # Fast and free model
    temperature=0,  # 0 means "be strict and factual", not creative
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

# 4. Create the Prompt (The Instructions)
parser = JsonOutputParser(pydantic_object=LogAnalysis)

dispatcher_prompt = PromptTemplate(
    template="""
    You are an expert Cybersecurity Analyst (Tier 1 SOC).
    Your job is to analyze server logs and detect potential security threats.
    
    Review the following log entry:
    "{log_entry}"
    
    Analyze it for patterns like:
    - SQL Injection (UNION SELECT, OR 1=1)
    - Path Traversal (../../etc/passwd)
    - Brute Force (Multiple failed logins)
    - XSS (Script tags)
    
    {format_instructions}
    """,
    input_variables=["log_entry"],
    partial_variables={"format_instructions": parser.get_format_instructions()},
)

# 5. Connect the Brain to the Prompt
dispatcher_chain = dispatcher_prompt | llm | parser

# 6. The Function we will call
def analyze_log(log_line):
    print(f"🕵️  Dispatcher is analyzing: {log_line[:50]}...")
    try:
        result = dispatcher_chain.invoke({"log_entry": log_line})
        return result
    except Exception as e:
        return {"error": str(e)}

# --- TEST AREA (Run this file directly to test) ---
if __name__ == "__main__":
    # Test 1: A Safe Log
    safe_log = '10.0.0.1 - - [12/Feb/2026:14:00:00] "GET /home.html HTTP/1.1" 200 532'
    print("\nTest 1 (Safe):", analyze_log(safe_log))

    # Test 2: An SQL Injection Attack
    attack_log = '192.168.1.105 - - [12/Feb/2026:14:05:00] "GET /login.php?user=admin\' OR \'1\'=\'1 HTTP/1.1" 403 0'
    print("\nTest 2 (Attack):", analyze_log(attack_log))