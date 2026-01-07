from dotenv import load_dotenv
from openai import OpenAI
import requests
import json
import os


load_dotenv()

Client = OpenAI()

# def get_weather(city: str):
#     url = f"https://wttr.in/{city.lower()}?format=%C+%t"
#     response = requests.get(url)

#     if response.status_code == 200:
#         return f"The weathe in {city} is {response.text}"
#     return "something went wrong"

def get_weather(city: str):
    url = f"https://wttr.in/{city.lower()}?format=%C+%t"
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    try:
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code == 200:
            return f"The weather in {city} is {response.text}"
        return f"something went wrong: {response.status_code}"
    except requests.exceptions.RequestException as e:
        return f"Failed to fetch weather: {e}"

def runCommand(cmd: str):
    result = os.system(cmd)
    return result

availableTool = {
    "get_weather": get_weather,
    "runCommand": runCommand
}

SYSTEM_PROMPT = """
    You're an expert AI Assistant in resolving user queries using chain of thought.
    You work on START, PLAN and OUPUT steps.
    You need to first PLAN what needs to be done. The PLAN can be multiple steps.
    Once you think enough PLAN has been done, finally you can give an OUTPUT.
    You can also call a tool if required from the list of available tools.
    for every tool call wait for the observe step which is the output from the called tool.


    Output JSON Format:
    { "step": "START" | "PLAN" | "OUTPUT" | "TOOL", "content": "string", "tool": "string", "input": "string" }

    Available Tools:
    - get_weather(city: str): Takes city name as an input string and returns the weather info about the city.
    - runCommand(cmd: str): Take user input command from the user, run the linux, unix system command and returns the response
    
    Example 1:
    START: Hey, Can you solve 2 + 3 * 5 / 10
    PLAN: { "step": "PLAN", "content": "Seems like user is interested in math problem" }
    PLAN: { "step": "PLAN", "content": "looking at the problem, we should solve this using BODMAS method" }
    PLAN: { "step": "PLAN", "content": "Yes, The BODMAS is correct thing to be done here" }
    PLAN: { "step": "PLAN", "content": "first we must multiply 3 * 5 which is 15" }
    PLAN: { "step": "PLAN", "content": "Now the new equation is 2 + 15 / 10" }
    PLAN: { "step": "PLAN", "content": "We must perform divide that is 15 / 10  = 1.5" }
    PLAN: { "step": "PLAN", "content": "Now the new equation is 2 + 1.5" }
    PLAN: { "step": "PLAN", "content": "Now finally lets perform the add 3.5" }
    PLAN: { "step": "PLAN", "content": "Great, we have solved and finally left with 3.5 as ans" }
    OUTPUT: { "step": "OUTPUT", "content": "3.5" }

    Example 2:
    START: What is the weather of Delhi?
    PLAN: { "step": "PLAN", "content": "Seems like user is interested in getting weather of Delhi in India" }
    PLAN: { "step": "PLAN", "content": "Lets see if we have any available tool from the list of available tools" }
    PLAN: { "step": "PLAN", "content": "Great, we have get_weather tool available for this query." }
    PLAN: { "step": "PLAN", "content": "I need to call get_weather tool for delhi as input for city" }
    TOOL: { "step": "TOOL", "tool": "get_weather", "input": "delhi" }
    OBSERVE: { "step": "OBSERVE", "tool": "get_weather", "output": "The temp of delhi is cloudy with 20 C" }
    PLAN: { "step": "PLAN", "content": "Great, I got the weather info about delhi" }
    OUTPUT: { "step": "OUTPUT", "content": "The current weather in delhi is 20 C with some cloudy sky." }
    
"""

# def main():
#     user_query = input("> ")
#     response = Client.chat.completions.create(
#         model="gpt-4.1-nano",
#         messages=[
#             {"role":"user", "content": user_query}
#         ]
#     )

#     print(f"🤖: {response.choices[0].message.content}")


# print(get_weather("kathmandu"))

messageHistory = [
    {"role": "system", "content": SYSTEM_PROMPT}
]

user_query = input("> ")
messageHistory.append({"role": "user", "content": user_query})

while True:
    response = Client.chat.completions.create(
        model="o4-mini",
        response_format={"type": "json_object"},
        messages=messageHistory
    )

    rawResult = response.choices[0].message.content
    messageHistory.append({"role":"assistant", "content": rawResult})

    try:
        parsedResult = json.loads(rawResult)
    except json.JSONDecodeError as e:
        print(f"JSON parsing failed: {e}")
        break

    if parsedResult["step"] == "START":
        print("🔥", parsedResult["content"])
        continue

    if parsedResult["step"] == "PLAN":
        print("🧠", parsedResult["content"])
        continue
    
    if parsedResult["step"] == "TOOL":
        toolToCall = parsedResult["tool"]
        inputCity = parsedResult["input"]

        print(f"🛠️: {toolToCall}({inputCity})")

        responseData = responseData = availableTool[toolToCall](inputCity)
        print(f"🛠️: {toolToCall}({inputCity}) = {responseData}")

        messageHistory.append({"role": "developer", "content":  json.dumps(
            {"step": "OBSERVE", "tool": toolToCall, "input": inputCity, "output": responseData}  
        )})
        continue

    if parsedResult["step"] == "OUTPUT":
        print("🤖 ", parsedResult["content"])
        break


print("\n\n")