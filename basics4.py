#here we are using async function, to invoke those function we need to call asyncio.run(funname())
import asyncio
import os

from autogen_agentchat.agents import AssistantAgent, UserProxyAgent
from autogen_agentchat.conditions import MaxMessageTermination, TextMentionTermination
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient

os.environ["OPENAI_API_KEY"] = ""

async def main1():
    model_client = OpenAIChatCompletionClient(model="gpt-4o")
    assistant = AssistantAgent(name="MathTutorr", model_client=model_client,
                            system_message="You are helpful math tutor. Help the user solve math problems step by step"
                            "When the user says 'THANKS DONE' or similar, acknowledge and say 'LESSON COMPLETE' to end session.")
    user_proxy=UserProxyAgent(name="Student")
    team=RoundRobinGroupChat(participants=[user_proxy, assistant],
                             termination_condition=TextMentionTermination("LESSON COMPLETE"))
    await Console(team.run_stream(task="I need help with algebra problem"))
    await model_client.close()

asyncio.run(main1())