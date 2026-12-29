from langchain.agents import create_agent
from Prompts import app_agent_prompt

app_agent = create_agent(
    model="google_genai:gemini-3.5-flash-lite",
    system_prompt=[app_agent_prompt]
)

app_agent_response = app_agent.invoke(
    {"messages": [{"role":"user","content": app_agent_prompt}]}
)

print(app_agent_response["messages"][-1].content_blocks)