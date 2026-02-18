import chainlit as cl
from app.graph import workflow  # Import the graph we built
import json

# This compiles the graph so it's ready to use
app = workflow.compile()

@cl.on_chat_start
async def start():
    """
    This runs when you open the website.
    """
    await cl.Message(
        content="🛡️ **Auto-SOC Active.**\n\nI am ready to analyze server logs. Paste a log line below to begin investigation."
    ).send()

@cl.on_message
async def main(message: cl.Message):
    """
    This runs every time you send a message.
    """
    log_line = message.content
    
    # 1. Notify user that work has started
    msg = cl.Message(content="")
    await msg.send()
    
    # 2. Run the Swarm (The Graph)
    async with cl.Step(name="Dispatcher Agent") as step:
        step.input = log_line
        
        # Invoke our LangGraph application
        result = await cl.make_async(app.invoke)({"log_line": log_line})
        
        # Check if Dispatcher found anything
        if result['is_suspicious']:
            step.output = f"⚠️ Threat Detected! Risk Score: {result['risk_score']}"
        else:
            step.output = "✅ Log looks safe."

    # 3. Handle the Result
    
    # A) SHOW HUNTER REPORT
    if result.get("hunter_report"):
        await cl.Message(
            author="Hunter Agent",
            content=f"{result['hunter_report']}"
        ).send()

    # B) SHOW ENFORCER ACTION (This was missing!)
    if result.get("final_action"):
        await cl.Message(
            author="Enforcer Agent",
            content=f"{result['final_action']}"
        ).send()
        
    # C) IF SAFE
    elif not result['is_suspicious']:
        await cl.Message(
            content=f"✅ **Analysis Complete.**\n\nThe log entry appears benign. No further action required."
        ).send()