import os
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()

def get_weather(city:str)->str:
    """get the weather for a given city."""
    return f"its always sunny in {city}"

model=ChatGroq(
    model="openai/gpt-oss-120b",temperature=0
)


agent=create_agent(
    model=model,
    tools=[get_weather],
    system_prompt="you are a helpful assistant."
)

result=agent.invoke({
    "messages":[{"role":"user","content":"whats the weather in san francisco?"}]
})

print(result["messages"][-1].content)

print("\n"+"="*50   )