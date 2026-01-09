#here we are using async function, to invoke those function we need to call asyncio.run(funname())
import asyncio
import os

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.conditions import MaxMessageTermination
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient

os.environ["OPENAI_API_KEY"] = ""

async def main1():
    model_client = OpenAIChatCompletionClient(model="gpt-4o")
    agent1 = AssistantAgent(name="MathTeacher", model_client=model_client,
                            system_message="You are a math teacher, explain the concepts clearly and ask follow-up questions")
    agent2 = AssistantAgent(name="Student", model_client=model_client,
                            system_message="You are a student, ask questions and show your thinking process")
    team=RoundRobinGroupChat(participants=[agent1, agent2],
                             termination_condition=MaxMessageTermination(max_messages=6))
    await Console(team.run_stream(task="Let's discuss what is multiplication and how it works"))
    await model_client.close()

asyncio.run(main1())