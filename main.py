import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from functions.schemas import (
    schema_get_files_info, 
    schema_get_file_content, 
    schema_write_file, 
    schema_run_python_file
)
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()
messages = [types.Content(role="user", parts=[types.Part(text=args.prompt)])]

def get_available_tools():
    """Get all available function declarations"""
    return types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_write_file,
            schema_run_python_file
        ]
    )

def call_function(function_call_part, verbose=False):
    """Execute the requested function"""
    function_name = function_call_part.name
    function_args = function_call_part.args.copy()
    function_args['working_directory'] = './calculator'
    
    if verbose:
        print(f"Calling function: {function_name}({function_args})")
    else:
        print(f" - Calling function: {function_name}")
    
    functions = {
        'get_files_info': get_files_info,
        'get_file_content': get_file_content,
        'write_file': write_file,
        'run_python_file': run_python_file
    }
    
    if function_name not in functions:
        return types.Content(role="tool", parts=[types.Part.from_function_response(
            name=function_name, response={"error": f"Unknown function: {function_name}"}
        )])
    
    try:
        result = functions[function_name](**function_args)
        return types.Content(role="tool", parts=[types.Part.from_function_response(
            name=function_name, response={"result": result}
        )])
    except Exception as e:
        return types.Content(role="tool", parts=[types.Part.from_function_response(
            name=function_name, response={"error": str(e)}
        )])

def print_verbose_info(response, prompt=None):
    """Print verbose information if enabled"""
    if args.verbose and prompt:
        print(f"User prompt: {prompt}")
    if args.verbose and hasattr(response, 'usage_metadata') and response.usage_metadata:
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

def run_agent_loop():
    """Main agent loop for conversation"""
    available_functions = get_available_tools()
    
    response = client.models.generate_content(
        model='gemini-2.5-flash', 
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=types.Content(parts=[types.Part(text=system_prompt)])
        )
    )
    
    print_verbose_info(response, args.prompt)
    
    for iteration in range(20):
        for candidate in response.candidates:
            messages.append(candidate.content)
        
        if not response.function_calls and response.text:
            print(response.text)
            return
        
        if response.function_calls:
            function_results = []
            for function_call in response.function_calls:
                function_result = call_function(function_call, args.verbose)
                function_results.append(function_result.parts[0])
                
                if args.verbose:
                    print(f"-> {function_result.parts[0].function_response.response}")
            
            messages.append(types.Content(role="user", parts=function_results))
            
            response = client.models.generate_content(
                model='gemini-2.5-flash', 
                contents=messages,
                config=types.GenerateContentConfig(
                    tools=[available_functions],
                    system_instruction=types.Content(parts=[types.Part(text=system_prompt)])
                )
            )
            
            print_verbose_info(response)
    
    print("Maximum iterations reached without completion")

run_agent_loop()