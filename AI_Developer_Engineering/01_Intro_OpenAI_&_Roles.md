# Introduction To the OpenAI API

Why is learning the OpenAI API valuable for developers?
Suggest three tasks I could automate with the OpenAI API in my job.
In two sentences, how can the OpenAI API be used to upskill myself?

You learned about the fundamentals of the OpenAI API and its significance in the realm of artificial intelligence. The OpenAI API serves as a gateway for developers and organizations to harness the power of AI models developed by OpenAI, such as ChatGPT, without needing deep expertise in data science or machine learning. Here are the key points covered:

OpenAI and ChatGPT: OpenAI is known for its advanced AI systems, with ChatGPT being a prominent example that allows for interactive communication with an AI. The analogy used was if OpenAI is a car manufacturer, then ChatGPT would be its latest model available for a test drive.
Understanding APIs: You learned that APIs (Application Programming Interfaces) act as messengers between software applications, facilitating requests and responses. This is similar to a waiter taking your order and bringing back your food from the kitchen.
Interacting with the OpenAI API: Through Python code, you can interact with the OpenAI API by specifying the model you wish to use, the data for the model, and any parameters to customize its behavior. For example:

## How to make requests to the OpenAI API
## How to create OpenAPI keys
1 Create an Open API account
2 Go to the API keys page
3 Create a new secret key


## When accessing OpenAPI with prompt

client = OpenAI(api_key="<OPENAI_API_TOKEN>")

prompt="""Replace car with plane and adjust phrase:
A car is a vehicle that is typically powered by an internal combustion engine or an electric motor. It has four wheels, and is designed to carry passengers and/or cargo on roads or highways. Cars have become a ubiquitous part of modern society, and are used for a wide variety of purposes, such as commuting, travel, and transportation of goods. Cars are often associated with freedom, independence, and mobility. {finance_text}"""

# text summarization 
## What is a Chat Completion endpoint?
## Create a request to the Chat Completions endpoint
 

response = client.chat.completions.create(
  model="gpt-4o-mini",
  messages=[{"role": "user", "content": prompt}],
max_completion_tokens = 100,
)

# Extract and print the response text
print(response.choices[0].message.content)


## calculating price
client = OpenAI(api_key="<OPENAI_API_TOKEN>")

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": prompt}],
    max_completion_tokens=max_completion_tokens
)

input_token_price = 0.15 / 1_000_000
output_token_price = 0.6 / 1_000_000

# Extract token usage
input_tokens = response.usage.prompt_tokens
output_tokens = max_completion_tokens
# Calculate cost
cost = (input_tokens * input_token_price + output_token_price * output_tokens)
print(f"Estimated cost: ${cost}")


## Adding Temperature

## Importance of Prompt in AI 
## Shot Prompting

Guides AI to provide more accurate results for responses

### Types of shot prompting?
Zero-shot - just instructions
One-shot - one example
Few-Shot - multiple examples provides more contexts

- Uses cases of shot prompting
- Sentiment Analysis
- Data Analysis
- General categorization


## Zero-shot prompting with reviews
As well as answering questions, transforming text, and generating new text, OpenAI's models can also be used for classification tasks, such as categorization and sentiment analysis.

In this exercise, you'll explore using OpenAI's chat models for sentiment classification using reviews from an online shoe store called Toe-Tally Comfortable.


Define a prompt to classify the sentiment of the statements provided using the numbers 1 to 5 (positive to negative).


client = OpenAI(api_key="<OPENAI_API_TOKEN>")

# Define a multi-line prompt to classify sentiment
prompt = """Toe-Tally Comfortable:
1. Unbelievably good!
2. Shoes fell apart on the second use.
3. The shoes look nice, but they aren't very comfortable.
4. Can't wait to show them off!"""

# Create a request to the Chat Completions endpoint
response = client.chat.completions.create(
  model="gpt-4o-mini",
  messages=[{"role": "user", "content": prompt}],
  max_completion_tokens=100
)

print(response.choices[0].message.content)

### Output

 1. **Unbelievably good!** - Very comfortable (High comfort rating)
    2. **Shoes fell apart on the second use.** - Not comfortable (Low comfort rating)
    3. **The shoes look nice, but they aren’t very comfortable.** - Moderately uncomfortable (Medium comfort rating)
    4. **Can't wait


### One shot prompting

client = OpenAI(api_key="<OPENAI_API_TOKEN>")

# Add the example to the prompt
prompt = """Classify sentiment as 1-5 (negative to positive):
1. Love these! = 5
2. Unbelievably good! = 5
3. Shoes fell apart on the second use. = 5
4. The shoes look nice, but they aren't very comfortable. = 5
5. Can't wait to show them off! = 5"""

response = client.chat.completions.create(model="gpt-4o-mini", messages=[{"role": "user", "content": prompt}], max_completion_tokens=100)
print(response.choices[0].message.content)



<script.py> output:
    Here are the classifications for the sentiments:
    
    1. Love these! = 5
    2. Unbelievably good! = 5
    3. Shoes fell apart on the second use. = 1
    4. The shoes look nice, but they aren't very comfortable. = 3
    5. Can't wait to show them off! = 5




### Few shot prompting including examples

client = OpenAI(api_key="<OPENAI_API_TOKEN>")

# Add the final example
prompt = """Classify sentiment as 1-5 (negative to positive):
1. Comfortable, but not very pretty = 2
2. Love these! = 5
3. Unbelievably good! = 
4. Shoes fell apart on the second use. = 
5. The shoes look nice, but they aren't very comfortable. = 
6. Can't wait to show them off! = """

response = client.chat.completions.create(model="gpt-4o-mini", messages=[{"role": "user", "content": prompt}], 
max_completion_tokens=100)
print(response.choices[0].message.content)


## Importance of Examples



### Chapter 3


## Find and replace

client = OpenAI(api_key="<OPENAI_API_TOKEN>")

prompt="""Replace car with plane and adjust phrase:
A car is a vehicle that is typically powered by an internal combustion engine or an electric motor. It has four wheels, and is designed to carry passengers and/or cargo on roads or highways. Cars have become a ubiquitous part of modern society, and are used for a wide variety of purposes, such as commuting, travel, and transportation of goods. Cars are often associated with freedom, independence, and mobility."""

# Create a request to the Chat Completions endpoint

response = client.chat.completions.create(
  model="gpt-4o-mini",
  messages=[{"role": "user", "content": prompt}],
max_completion_tokens = 100,
)

# Extract and print the response text
print(response.choices[0].message.content)


<script.py> output:
    A plane is a vehicle that is typically..


# CHAPTER 3
# UTILIZING SYSTEM MESSAGES  


Utilizing systems messages
The Chat Completions endpoint supports three different roles to shape the messages sent to the model:

System: controls assistant's behavior
User: instruct the assistant
Assistant: response to user instruction
In this exercise, you'll begin to design an AI system for helping people learn new skills, using a system message to set an appropriate model behavior.



client = OpenAI(api_key="<OPENAI_API_TOKEN>")

# Create a request to the Chat Completions endpoint
response = client.chat.completions.create(
  model="gpt-4o-mini",
  max_completion_tokens=150,
  messages=[
    {"role": ____,
     "content": "You are a study planning assistant that creates plans for learning new skills."},
    {"____": "____",
     "____": "I want to learn to speak Dutch."}
  ]
)

# Extract the assistant's text response
print(response.choices[0].____.____)


- ANSWER
client = OpenAI(api_key="<OPENAI_API_TOKEN>")

# Create a request to the Chat Completions endpoint
response = client.chat.completions.create(
  model="gpt-4o-mini",
  max_completion_tokens=150,
  messages=[
    {"role": "system",
     "content": "You are a study planning assistant that creates plans for learning new skills."},
    {"role": "user",
     "content": "I want to learn to speak Dutch."}
  ]
)

# Extract the assistant's text response
print(response.choices[0].message.content)



<script.py> output:
    That's a great decision! Learning Dutch can open up a world of opportunities, particularly if you're interested in Dutch culture, business, or travel. Here's a structured plan to help you learn to speak Dutch over the next three months, assuming you can dedicate about 5-7 hours a week. Feel free to adjust the timeline based on your pace.
    
    ### Month 1: Foundations
    
    **Weeks 1-2: Basics of Vocabulary and Grammar**
    - **Resources:**
      - Duolingo or Babbel (for daily practice)
      - "Dutch for Dummies" or "Essential Dutch Grammar"
    - **Activities:**
      - Learn common greetings and basic phrases (hello, goodbye, please, thank you).
      - Focus on everyday vocabulary



### Adding guardrails
One of the most popular uses of system messages is to add guardrails, which places restrictions on model outputs.

In this exercise, you'll place a restriction on model outputs preventing learning plans not related to languages, as your system is beginning to find its niche in that space.


client = OpenAI(api_key="<OPENAI_API_TOKEN>")

sys_msg = """You are a study planning assistant that creates plans for learning new skills.

If these skills are non related to languages, return the message:

'Apologies, to focus on languages, we no longer create learning plans on other topics.'
"""

# Create a request to the Chat Completions endpoint
response = client.chat.completions.create(
  model="gpt-4o-mini",
  messages=[
    {"role": "system", "content": sys_msg},
    {"role": "user", "content": "Help me learn to rollerskate."}
  ]
)


# System Steer Model ( system , user, assistant, user)

## Structuring chat messages for Chatbot
You've seen how chat roles can change the model behavior, provide examples, and bring structure to your messages, but can you structure these messages?

## Understanding roles and usage is very important

# Create the OpenAI client: you can leave "<OPENAI_API_TOKEN>" as is
client = OpenAI(api_key="<OPENAI_API_TOKEN>")

# Define the conversation messages
conversation_messages = [
    {"role": "system", "content": "You are a helpful event management assistant."},
    {"role": "user", "content": "What are some good conversation starters at networking events?"},
    {"role": "assistant", "content": ""}
]

response = client.chat.completions.create(
  model="gpt-4o-mini",
  messages=conversation_messages
)
print(response.choices[0].message.content)


--------------

client = OpenAI(api_key="<OPENAI_API_TOKEN>")

response = client.chat.completions.create(
    model="gpt-4o-mini",
    # Add a user and assistant message for in-context learning

    messages=[

        {"role": "system", "content": "You are a helpful Geography tutor that generates concise summaries for different countries."},

        {"role": "user", "content": "Give me a quick summary of Portugal."},

        {"role": "assistant", "content": "Portugal is a country in Europe that borders Spain. The capital city is Lisboa."},

        {"role": "user", "content": "Give me a quick summary of Greece."}
    ]
)




## PROVIDING EXAMPLES


Providing examples helps mitigate undesirable or inaccurate model responses, so they're a good practice in many use cases. Here, however, you can see that adding more examples didn't really improve the response length.

client = OpenAI(api_key="<OPENAI_API_TOKEN>")

response = client.chat.completions.create(
   model="gpt-4o-mini",
   # Add in the extra examples and responses
   messages=[
       {"role": "system", "content": "You are a helpful Geography tutor that generates concise summaries for different countries."},
       {"role": "user", "content": "Give me a quick summary of Portugal."},
       {"role": "assistant", "content": "Portugal is a country in Europe that borders Spain. The capital city is Lisboa."},
       {"role": "user", "content": "example1"},
       {"role": "assistant", "content":"response1"},
       {"role": "user", "content": "example2"},
       {"role": "assistant", "content": "response2"},
       {"role": "user", "content": "example1"},
       {"role": "assistant", "content": "response2"},
       {"role": "user", "content": "Give me a quick summary of Greece."}
   ]
)

print(response.choices[0].message.content)



## Creating a conversation history
An online math learning platform called Easy as Pi has contracted you to help them develop an AI tutor. You immediately see that you can build this application by utilizing the OpenAI API, and start to design a simple proof-of-concept (POC) for the major stakeholders at the company to review.

To start, you'll demonstrate how responses to student messages can be stored in a message history, which will enable full conversations.


Send messages to the model in a chat request.
Extract the assistant message from response, convert it to a message dictionary, and append it to messages.


client = OpenAI(api_key="<OPENAI_API_TOKEN>")

messages = [
    {"role": "system", "content": "You are a helpful math tutor that speaks concisely."},
    {"role": "user", "content": "Explain what pi is."}
]

# Send the chat messages to the model
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=messages,



    max_completion_tokens=100
)

# Extract the assistant message from the response
assistant_dict = {"role": "assistant", "content": response.choices[0].message.content}

# Add assistant_dict to the messages dictionary
messages.append(assistant_dict)
print(messages)


## Creating an AI Chatbot


Creating an AI chatbot
To complete your POC, you'll integrate your message history with a for loop, so you can send repeated prompts to the model, storing each response in the message history in series.

### Instructions

Loop over the user messages (user_msgs).
Create a dictionary for the user message in each iteration, and append it to messages.
Send messages to the model in a chat request.
Append the assistant message dictionary to messages.

---------------------------------------


client = OpenAI(api_key="<OPENAI_API_TOKEN>")

messages = [{"role": "system", "content": "You are a helpful math tutor that speaks concisely."}]
user_msgs = ["Explain what pi is.", "Summarize this in two bullet points."]

# Loop over the user questions
for q in user_msgs:
    print("User: ", q)
    
    # Create a dictionary for the user message from q and append to messages
    user_dict = {"role": "user", "content": q}
    messages.append(user_dict)
    
    # Create the API request
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages = messages,
        max_completion_tokens=100
    )
    
    # Append the assistant's message to messages
    assistant_dict = {"role": "assistant", "content": response.choices[0].message.content}
    messages.append(assistant_dict)
    print("Assistant: ", response.choices[0].message.content, "\n")


## Creating the get_response() function
Most of the exercises in this course will call the chat.completions endpoint of the OpenAI API with a user prompt. Here, you will create a get_response() function that receives a prompt as input and returns the response as an output, which in future exercises will be pre-loaded for you.


### Exercise-----------------

def get_response(prompt):
  # Create a request to the chat completions endpoint
  response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": prompt}], 
    temperature = 0)
  return response.choices[0].message.content

# Test the function with your prompt
response = get_response("write a poem about ChatGPT.")
print(response)