# DEFINING CALLING FUNCTION

### using the tool method

client = OpenAI(api_key="<OPENAI_API_TOKEN>")

response= client.chat.completions.create(
    model="gpt-4o-mini",
    # Add the message
    messages=message_listing,
    # Add your function definition
    tools=function_definition
)

# Print the response
print(response.choices[0].message.tool_calls[0].function.arguments)


### Building a function dictionary
You are working on a research project where you need to extract key information from a collection of scientific research papers. The goal is to create a summary of key information from the papers you are given, that includes the title and year of publication. To compile this, you decide to use the OpenAI API with function calling to extract the key information.

The get_response() function and messages, containing the text of the research paper, have been preloaded. The function_definition variable has also partially been filled already.

Instructions
100 XP
Define the function 'type' parameter.
Define the 'properties' parameters to extract the title and year of publication from research papers


### client = OpenAI(api_key="<OPENAI_API_TOKEN>")

# Define the function parameter type
function_definition[0]['function']['parameters']['type'] = 'object'

# Define the function properties
function_definition[0]['function']['parameters']['properties'] =  {
    'title': {'type': 'string', 'description': 'Title of the research paper'},
    'year': {'type': 'string', 'description': 'Year of publication of the research paper'}
}

response = get_response(messages, function_definition)
print(response)


#### Define a function to return the dictionary containing the output data, as found in the response under arguments.





#### Append to the function definition to return the additional message responding to the customer review: the function should have name, description and parameters specified, and the parameters should be type and properties


Parallel function calling
After extracting the data from customers' reviews for the marketing team, the company you're working for asks you if there's a way to generate a response to the customer that they can post on their review platform. You


client = OpenAI(api_key="<OPENAI_API_TOKEN>")

# Append the second function
function_definition.append({'type': 'function', 'function':{'name': 'reply_to_review', 'description': 'Reply politely to the customer who wrote the review', 'parameters': {'type': 'object', 'properties': {'reply': {'type': 'string','description': 'Reply to post in response to the review'}}}}})

response = get_response(messages, function_definition)

# Print the response
print(response)

### Setting specific function

client = OpenAI(api_key="<OPENAI_API_TOKEN>")

response= client.chat.completions.create(
    model=model,
    messages=messages,
    # Add the function definition
    tools=function_definition,
    # Specify the function to be called for the response
    tool_choice={"type": "function", "function": {"name": "extract_review_info"}}
)

# Print the response
print(response.choices[0].message.tool_calls[0].function.arguments)


##