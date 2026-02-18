import sys
import os

# Add the parent directory to the system path so Python can find 'app'
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Import the tool we just verified
from app.tools.virustotal import check_ip_reputation

load_dotenv()

# 1. Initialize the Brain (Using the model that worked for you)
llm = ChatGoogleGenerativeAI(
    model="gemini-flash-latest", 
    temperature=0,
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

# 2. Define the Prompt (The Persona)
hunter_prompt = PromptTemplate(
    template="""
    You are a Threat Intelligence Analyst (Hunter).
    
    We have detected a suspicious IP address: {ip_address}
    
    Here is the raw intelligence report from VirusTotal:
    "{vt_report}"
    
    Your Job:
    Analyze this report. Is this a confirmed malicious actor?
    If yes, classify the threat level (LOW, MEDIUM, HIGH, CRITICAL).
    
    Return a short, actionable conclusion.
    """,
    input_variables=["ip_address", "vt_report"],
)

# 3. Connect the Chain
hunter_chain = hunter_prompt | llm | StrOutputParser()

# 4. The Function to Run the Agent
def investigate_ip(ip_address):
    print(f"🕵️ Hunter is investigating IP: {ip_address}...")
    
    # Step A: Get the raw data using the tool
    vt_result = check_ip_reputation(ip_address)
    
    # Step B: Let the AI think about it
    conclusion = hunter_chain.invoke({
        "ip_address": ip_address, 
        "vt_report": vt_result
    })
    
    return {
        "raw_data": vt_result, 
        "analysis": conclusion
    }

# --- TEST AREA ---
if __name__ == "__main__":
    # Test with the known bad IP
    bad_ip = "185.220.101.43"
    result = investigate_ip(bad_ip)
    
    print("\n--- 🕵️ Hunter Report ---")
    print(f"Target: {bad_ip}")
    print(f"Raw Intel: {result['raw_data']}")
    print(f"AI Conclusion: {result['analysis']}")