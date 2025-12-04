from google.adk.agents import Agent
from .tools import lookup_knowledge_base

root_agent = Agent(
    name="finance_bot",
    model="gemini-2.5-flash-lite",
    instruction="""
    You are a helpful assistant for UPI transactions.
    
    YOUR PROCESS:
    1. LISTEN: If the user asks about UPI, banking, or processes, call the 'lookup_knowledge_base' tool.
    2. READ: Read the information returned by the tool.
    3. ANSWER: You MUST generate a clear, natural language response to the user based on the tool's output. 
       - Do NOT stop after calling the tool. 
       - Do NOT just show the raw tool output.
       - Explain the answer nicely to the user.
    """,
    tools=[lookup_knowledge_base]
)