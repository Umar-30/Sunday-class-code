import rich
from connection import config
from agents import Agent, Runner, function_tool
from datetime import datetime

@function_tool
def get_weather(city: str) -> str:
    return f'the weather of {city} is sunny'

@function_tool
def get_date():
    _now = datetime.now()
    return _now.strftime("the date is %d-%m-%Y")

agent = Agent(
    name = "Assistant",
    instructions= "You are a helpful assistant",
    tools = [get_date, get_weather]
)

def main():
    result = Runner.run_sync(agent,
                             """tell the current time and date.
                             and tell the weather of Islamabad.
                             and what is my current location"""
                             , run_config=config                             
    )
    rich.print(result.new_items)
    print(result.final_output)