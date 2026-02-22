# PROMPT ENGINEERING

## Exploring prompt engineering
Prompt engineering refers to crafting effective prompts to guide the language model towards the intended response. By refining your prompts, you can achieve better results and guide the model towards generating more accurate and useful responses. Your task in this exercise is to modify the prompt you used in the previous exercise.

Prompt engineering helps remove hallucinations and unwant answers-

Elements of Good Prompt Engineering is:
1. Instructions
2. Examples / Context
3. Input data
4. Output indicator


Perfect Prompt enables "temperature" and max-tokens, input/output pairs
## Exercise -----------

Craft a prompt that asks the model to generate a poem about ChatGPT while ensuring that it is written in basic English that a child can understand.
Get the response using the get_response() function.

## Solution 

def get_response(prompt):

client = OpenAI(api_key="<OPENAI_API_TOKEN>")

# Craft a prompt that follows the instructions
prompt = """ Generate a poem about ChatGPT in basic English that a child can understand.

 """
# Get the response
response = client.chat.completions.create(model="gpt-4o-mini", messages=[{"role": "user", "content": prompt}], 
max_completion_tokens=100)

response = get_response("write a poem about ChatGPT.")
print(response)



## KEY PRINCIPLES OF PROMPT ENGINEERING

3 Principles of Prompt Engineering
- Effective / Appropriate action verbs - write, complete, explain, describe (descriptive)


- Detailed and precise instructions eg specify how many paragraphs, limits, maximum words
  
- Well-structured delimited prompts eg use delimiters like brackets, backticks, parenthesis eg using python f-strings


Effective Prompts

Effective prompts often use specific verbs like "write," "explain," "differentiate," "complete", which lead to clear and actionable tasks.
Effective prompts should have clear instructions, precise descriptions, and be well-structured.


### Exercise

Create a prompt asking to complete the variable story (provided to you as a string): use f-string, and delimit the story with triple backticks (```) to pass its content to the prompt.

client = OpenAI(api_key="<OPENAI_API_TOKEN>")

# Create a prompt that completes the story
prompt = f"""Complete the story delimited by triple backticks. 
 ```{story}```"""

# Get the generated response 
response = get_response(prompt)

print("\n Original story: \n", story)
print("\n Generated story: \n", response)



### Exercise 

follow specific guidelines when it comes to length and style.

Craft a prompt that completes the given story with only two paragraphs in the style of Shakespeare; use f-string, and delimit the story with triple backticks (```).


client = OpenAI(api_key="<OPENAI_API_TOKEN>")

# Create a request to complete the story
prompt = f"""Complete the story delimited by triple backticks with only two paragraphs using the style of Shakespeare. 
 ```{story}```"""

# Get the generated response
response = get_response(prompt)

print("\n Original story: \n", story)
print("\n Generated story: \n", response)


### Structured outputs and conditional prompts
Mastering structured outputs and conditional prompts will enhance your ability to communicate with language models effectively, making your AI applications more precise and adaptable. This skill is essential for creating clear, reliable interactions in your projects.


### Exercise 
Create a prompt that generates the table
  generates a table of 10 books, with columns for Title, Author, and Year, that you should read given that you are a science fiction lover



client = OpenAI(api_key="<OPENAI_API_TOKEN>")

# Create a prompt that generates the table
prompt = """  generates a table of 10 books, with columns for Title, Author, and Year, that you should read given that you are a science fiction lover."""

# Get the response
response = get_response(prompt)
print(response)


## Exercise Customizing output format
You work as a developer at a startup that offers a text analysis platform for content creators. Your platform helps users automatically categorize and format their content, and you're now working on a new feature that detects the language of a given piece of text and generates a suitable title for that text in a custom format.

Create the instructions for the prompt, asking the model to determine the language and generate a suitable title for the pre-loaded text excerpt that will be provided using triple backticks (```) delimiters.


Create the output_format with directions to include the text, language, and title, each on a separate line, using 'Text:', 'Language:', and 'Title:' as prefixes for each line.
Create the final_prompt by combining all parts and the delimited text to use.

client = OpenAI(api_key="<OPENAI_API_TOKEN>")

# Create the instructions
instructions = "determine the language and generate a suitable title for the pre-loaded text excerpt that will be provided using triple backticks (```) delimiters"

# Create the output format
output_format = """Use the following format for the output:
-Text: <text we want the title>
-Language: <language of the title>
-Title: <the generated title>

"""

# Create the final prompt
prompt = instructions + output_format + f"``` {text}```"
response = get_response(prompt)
print(response)


### Exercise Create the instructions, with the directions to infer the language and the number of sentences of the given delimited text; then if the text contains more than one sentence, generate a suitable title for it, otherwise, write 'N/A' for the title.
Create the output_format, with directions to include the text, language, number of sentences, and title, each on a separate line,and ensure to use 'Text:', 'Language:', and 'Title:' as prefixes for each line.


client = OpenAI(api_key="<OPENAI_API_TOKEN>")

# Create the instructions
instructions = "You will be provided with a text delimited by triple backticks. Infer its language and the number of sentences it contains. Then, if the text has more than one sentence, generate a suitable title for it. Otherwise, if the text contains only one sentence, write 'N/A' for the title."

# Create the output format
output_format = """The output should follow this format:
          - Text: <the given text>
          - Language: <the text language>
          - Title: <the generated title, or N/A>'."""

prompt = instructions + output_format + f"```{text}```"
response = get_response(prompt)
print(response)