

# Making requests to the OpenAI API
# Accessing API Endpoints - endpoints are like doors to give access to API requests
# Sometimes to access the endpoint you need authentication to access the keys for authentications


from openai import OpenAI

client = OpenAI(api_key = "Enter key here")


response = client.chat.completions.create(
    model="gpt-4o-mini",
    max_completion_tokens=100, # controls the response length
  
    # Assign the correct role in the message list
    messages=[{"role": "user", "content": "What is the purpose of OPEN API"}]
)

print(response.choices[0].message.content)

# To make a request, you have to call the "response = client.chat.create()'
# Using the list dictionaries to set the messages
# Accessing the api attributes using dot notation for choices, content etc

# *Specifying an OpenAI model
# OpenAI offers multiple models for different use cases. In this exercise, you'll specify the model and define the role to structure your API requests.
# One key skill in working with APIs is extracting the right data from a structured response. 

# *Summarizing and editing text
# 1 Pass the prompt to the message
# 2 Set the prompt method with the f string and text inside bracelet
#  This lesson introduces techniques to transform and summarize text, which are essential skills for making sense of large amounts of information quickly and efficiently.
# Using the prompt method "prompt = f""" " {text}" (f string) for summarization

# Understanding tokens- sets the number of units for an output

# * Calculating cost depends on the number of models the the number of tokens processed
# Models are priced by cost/tokens
# cost = (input_tokens * input_token_price + output_tokens * output_token_price
# print (f"Estimated cost: ${cost})