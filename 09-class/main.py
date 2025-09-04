from agents import Agent, RunContextWrapper, Runner, function_tool
# class banane k lie import kiya hai 
from pydantic import BaseModel
from connection import config
import asyncio
import rich   # uv add rich

# class banai hai pydantic se local context k lie 
class UserInfo(BaseModel):
    user_id: int | str
    name: str

# class ka instence banaya hai 
user = UserInfo(user_id= 1312321, name="Ali Jawwad")

# function tool banaya hai jo local context lega or uska use karega
@function_tool
def get_user_info(wrapper: RunContextWrapper[UserInfo]):
    # rich.print(wrapper.context.name)
    return f'The user info is {wrapper.context}'

# Make Agent
personal_agent = Agent(
    name = "Agent",
    instructions="You are a helpful assistant, always call the tool to get user's information",
    tools=[get_user_info]
)
#  main  function of Runner is main local context  paas krna hai 
async def main():
    result = await Runner.run(
        personal_agent, 
        'What is the name', 
        run_config=config,
        context = user #Local context
        )
    rich.print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())