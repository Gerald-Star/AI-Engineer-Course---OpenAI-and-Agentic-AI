# CODE EXPLANATION AND GENERATION

focuses on creating and explaining code snippets, a key skill for turning ideas into working software solutions and understanding how programs operate behind the scene


### Code generation prompts
- problem description
- prompt
- script

// Input /output examples can be used

-----------------

Modifying code with multi-step prompts
You are a home improvement contractor specializing in flooring installations. You need to develop a Python function that calculates the area and perimeter of a rectangular floor in a room to help you determine the amount of flooring material required for the project.

You are given a string named function, which contains a starter function that calculates the area of a rectangular floor given its width and length. Using a multi-step prompt, you need to prompt the language model to modify this function to return the perimeter of the rectangle as well, and to test if the inputs (floor dimensions) are positive, and if not, display appropriate error messages.


-------------------------------------


client = OpenAI(api_key="<OPENAI_API_TOKEN>")

# Craft a chain-of-thought prompt that asks the model to explain what the function does
prompt ="""craft a chain-of-thought prompt that asks the model to explain the provided function step by step ```{function}```"""
 
response = get_response(prompt)
print(response)