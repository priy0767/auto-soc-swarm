import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

# 1. Initialize the Brain
llm = ChatGoogleGenerativeAI(
    model="gemini-flash-latest", 
    temperature=0,
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

# 2. Define the Prompt (The SysAdmin)
enforcer_prompt = PromptTemplate(
    template="""
    You are a Senior Network Security Engineer (Enforcer).
    
    The Hunter Agent has identified a threat.
    Target IP: {ip_address}
    Action Required: BLOCK
    Reason: {reason}
    
    Your Job:
    Generate the specific command to block this IP on a Linux server using 'iptables'.
    Also, write a brief confirmation message that the rule has been applied.
    
    Output Format:
    ```bash
    (The command here)
    ```
    (Your confirmation message here)
    """,
    input_variables=["ip_address", "reason"],
)

# 3. Connect the Chain
enforcer_chain = enforcer_prompt | llm | StrOutputParser()

def block_ip(ip_address, reason):
    print(f"👮 Enforcer is blocking IP: {ip_address}...")
    return enforcer_chain.invoke({"ip_address": ip_address, "reason": reason})