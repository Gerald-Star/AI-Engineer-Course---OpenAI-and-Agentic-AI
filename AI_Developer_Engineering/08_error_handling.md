# RATE LIMITS AND BATCHING

## Avoiding rate limits with retry
You've created a function to run Chat Completions with a custom message but have noticed it sometimes fails due to rate limits. You decide to use the @retry decorator from the tenacity library to avoid errors when possible.

Instructions
100 XP
Import the tenacity library with required functions: retry, wait_random_exponential, and stop_after_attempt.
Create an OpenAI API client.
Complete the retry decorators with the parameters required to start retrying at an interval of 5 seconds, up to 40 seconds, and to stop after 4 attempts.



# Import the tenacity library
from tenacity import (retry, stop_after_attempt, wait_random_exponential)

client = OpenAI(api_key="<OPENAI_API_TOKEN>")

# Add the appropriate parameters to the decorator
@retry(wait=wait_random_exponential(min=5, max=40), stop=stop_after_attempt(4))
def get_response(model, message):
    response = client.chat.completions.create(
      model=model,
      messages=[message]
    )
    return response.choices[0].message.content
print(get_response("gpt-4o-mini", {"role": "user", "content": "List ten holiday destinations."}))


Overview

This solution sets up an OpenAI API client and uses the tenacity library to automatically retry API calls with exponential backoff, starting at 5 seconds and capping at 40 seconds, stopping after 4 attempts.

Step-by-step breakdown

The required functions are imported from tenacity:
from tenacity import (retry, stop_after_attempt, wait_random_exponential)
An OpenAI API client is created with the provided API key.
The get_response function is decorated with @retry, using:
wait_random_exponential(min=5, max=40) to start retries at 5 seconds and cap at 40 seconds,
stop_after_attempt(4) to stop after 4 tries.
The function calls the OpenAI chat completion endpoint and returns the response content.
Why this solves the exercise

The solution correctly imports the necessary tenacity functions, configures the retry decorator with the specified timing and attempt limits, and demonstrates a working OpenAI API call. This fully meets the exercise requirements for robust, retry-enabled API usage.


### BATCHING

client = OpenAI(api_key="<OPENAI_API_TOKEN>")

messages = []
# Provide a system message and user messages to send the batch
messages.append({
            "role": "system",
            "content": "Convert each measurement, given in kilometers, into miles, and reply with a table of all measurements."
        })
# Append measurements to the message
[messages.append({"role": "user", "content": str(i) }) for i in measurements]

response = get_response(messages)
print(response)


## Overview

This solution prepares a conversation for the OpenAI API that requests the conversion of several measurements from kilometers to miles, and asks for the results in a table format. It sends each measurement as a separate user message, following a clear system instruction.

Step-by-step breakdown

The system message clearly instructs the AI to convert all provided measurements from kilometers to miles and to present the results in a table. This ensures the AI understands both the conversion and the desired output format.
Each measurement from the list is appended as an individual user message:
[messages.append({"role": "user", "content": str(i) }) for i in measurements]
This structure allows the AI to process each measurement separately, as if each were a distinct user input.
The messages list is then sent to the OpenAI API, and the response (which should be a table of conversions) is printed.
Why this solves the exercise

By combining a clear system instruction with individual user messages for each measurement, the solution ensures the AI receives all necessary information to perform the conversions and format the output as required. This approach directly fulfills the exercise's requirements for both input structure and output format.



# Setting token limits
An e-commerce platform just hired you to improve the performance of their customer service bot built using the OpenAI API. You've decided to start by ensuring that the input messages do not cause any rate limit issue by setting a limit of 100 tokens, and test it with a sample input message.

The tiktoken library has been preloaded.

## Solution

client = OpenAI(api_key="<OPENAI_API_TOKEN>")
input_message = {"role": "user", "content": "I'd like to buy a shirt and a jacket. Can you suggest two color pairings for these items?"}

# Use tiktoken to create the encoding for your model
encoding = tiktoken.encoding_for_model("gpt-4o-mini")
# Check for the number of tokens
num_tokens = len(encoding.encode(input_message['content']))

# Run the chat completions function and print the response
if num_tokens <= 100:
    response = client.chat.completions.create(model="gpt-4o-mini", messages=[input_message])
    print(response.choices[0].message.content)
else:
    print("Message exceeds token limit")



## Overview

This solution uses the tiktoken library to count the number of tokens in a user message for the gpt-4o-mini model. It only sends the message to the OpenAI API if the token count is within the allowed limit, then prints the model's response.

Step-by-step breakdown

The solution creates an encoding specific to the gpt-4o-mini model using:
encoding = tiktoken.encoding_for_model("gpt-4o-mini")
It encodes the message content and counts the tokens:
num_tokens = len(encoding.encode(input_message['content']))
If the message has 100 tokens or fewer, it sends the message to the OpenAI API and prints the response. Otherwise, it prints a warning.
Why this solves the exercise

By using tiktoken to create the correct encoding and count tokens, the solution ensures the message meets the token requirement before calling the API. This directly addresses all the exercise instructions and demonstrates proper use of both tiktoken and the OpenAI API.


Use .encoding_for_model() to obtain the encoding.
Use .encode() to obtain tokens from your message.