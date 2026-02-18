from typing import TypedDict, Annotated
from langchain_core.messages import BaseMessage
import operator

class AgentState(TypedDict):
    """
    This is the 'Folder' that gets passed between agents.
    Every agent can read from it and write to it.
    """
    # The raw log line we started with
    log_line: str
    
    # The analysis from the Dispatcher (Is it suspicious?)
    is_suspicious: bool
    risk_score: int
    attack_type: str
    
    # The IP address found in the log
    target_ip: str
    
    # The report from the Hunter (if needed)
    hunter_report: str
    
    # Final conclusion
    final_action: str