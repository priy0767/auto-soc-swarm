import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../')))

from langgraph.graph import StateGraph, END
from app.state import AgentState
from app.agents.dispatcher import analyze_log
from app.agents.hunter import investigate_ip
from app.agents.enforcer import block_ip  # <--- IMPORT THE NEW AGENT
import re

# --- NODES ---

def dispatcher_node(state: AgentState):
    log = state['log_line']
    result = analyze_log(log)
    return {
        "is_suspicious": result.get('is_suspicious', False),
        "risk_score": result.get('risk_score', 0),
        "target_ip": re.search(r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}', log).group(0) if result.get('is_suspicious') else None
    }

def hunter_node(state: AgentState):
    ip = state['target_ip']
    investigation = investigate_ip(ip)
    return {
        "hunter_report": investigation['analysis']
    }

def enforcer_node(state: AgentState):  # <--- NEW NODE
    ip = state['target_ip']
    reason = "Flagged as High Risk by Hunter"
    action = block_ip(ip, reason)
    return {
        "final_action": action
    }

# --- LOGIC ---

def decide_next_step(state: AgentState):
    if state['is_suspicious']:
        return "hunter"
    else:
        return "end"

# --- GRAPH BUILDING ---

workflow = StateGraph(AgentState)

# Add all 3 agents
workflow.add_node("dispatcher", dispatcher_node)
workflow.add_node("hunter", hunter_node)
workflow.add_node("enforcer", enforcer_node) # <--- ADDED

workflow.set_entry_point("dispatcher")

# Connect them: Dispatcher -> Hunter -> Enforcer -> END
workflow.add_conditional_edges(
    "dispatcher",
    decide_next_step,
    {
        "hunter": "hunter",
        "end": END
    }
)
workflow.add_edge("hunter", "enforcer") # <--- Hunter passes to Enforcer
workflow.add_edge("enforcer", END)      # <--- Enforcer finishes the job

app = workflow.compile()