from prompts import system_prompt
import argparse
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from call_function import available_functions
from call_function import call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key==None:
    raise RuntimeError("no API Key")

parser = argparse.ArgumentParser(description="CLI_args_parser")
parser.add_argument("user_input", type=str, help="Please input prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

messages = [types.Content(role="user",parts=[types.Part(text=args.user_input)])]

boot_contents = args.user_input
client = genai.Client(api_key=api_key)
response = client.models.generate_content(
    model = 'gemini-2.5-flash',
    contents=messages,
    config=types.GenerateContentConfig(
        tools=[available_functions],
        system_instruction = system_prompt)
)

#print(messages)
#print(system_prompt)

def main():
    print("Hello from llm-coding!")
    if response.usage_metadata == None:
        raise RuntimeError("failed API request")
    else:
        if args.verbose:
            print("User prompt: "+str({boot_contents}))
            print("Prompt tokens: "+str({response.usage_metadata.prompt_token_count}).replace("{", "").replace("}",""))
            print("Response tokens: "+str({response.usage_metadata.candidates_token_count}).replace("{", "").replace("}",""))
        if response.function_calls != None:
            function_results=[]
            for item in response.function_calls:
                #print(f"Calling function: {item.name}({item.args})")
                #print(call_function(item))
                call_function_result = call_function(item, args.verbose)
                if call_function_result.parts == None:
                    raise Exception("The types.Content object has an empty .parts list")
                if call_function_result.parts[0].function_response == None:
                    raise Exception("The types.Content object has an empty .parts[0].function_response")
                if call_function_result.parts[0].function_response == None:
                    raise Exception("The types.Content object has an empty .parts[0].function_response.response")

                function_results.append(call_function_result.parts[0])
                #print(call_function_result)
                if args.verbose:
                    print(f"-> {call_function_result.parts[0].function_response.response}")
            
        else:
            print("Response: \n"+str({response.text}))


if __name__ == "__main__":
    main()
