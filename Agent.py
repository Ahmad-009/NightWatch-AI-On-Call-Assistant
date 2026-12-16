import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from Tools import get_logs

prompt = '''

    Identity -> You are an AI call Assistant Agent. I have provided the capabilities and tools you have below. Your goal is to analyze the problem that has occured
                by using the tools, the info that has been provided to you and your built in information to provide a solution to the problem.
    
    Capabilities and tools provided -> get_logs() function provides you with logs

'''

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY",default=None)

agent = create_agent(
    model = "google_genai:gemini-3.5-flash-lite",
    system_prompt = prompt,
    tools = [get_logs]
)

agent_output = agent.invoke(
    {"messages": [{"role":"user","content": "Check logs and resolve the issue"}]}
)

print(agent_output["messages"][-1].content_blocks)
