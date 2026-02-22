# Controlling output structure with prompt types


## single-step prompt

client = OpenAI(api_key="<OPENAI_API_TOKEN>")

# Create a single-step prompt to get help planning the vacation
prompt = """ Plan my perfect beach vacation. State 5 best locations and tourist sites to visit.

"""

response = get_response(prompt)
print(response)
## One shot prompt
client = OpenAI(api_key="<OPENAI_API_TOKEN>")

# Create a one-shot prompt
prompt = """
     Q: Extract the odd numbers from {1, 3, 7, 12, 19}. A: Odd numbers = {1, 3, 7, 19}
     Q: Extract the odd numbers from {3, 5, 11, 12, 16}. A:
"""

response = get_response(prompt)
print(response)



### Exercise
Sentiment analysis with few-shot prompting
You're working on market research and your goal is to use few-shot prompting to perform sentiment analysis on customer reviews. You are assigning a number for a given customers conversation: -1 if the sentiment is negative, 1 if positive. You provide the following examples as previous conversations for the model to learn from.

The product quality exceeded my expectations -> 1
I had a terrible experience with this product's customer service -> -1
The OpenAI package has been pre-loaded for you.

Instructions
0 XP
Provide the examples as previous conversations assigning the text as context for the user role and the number as context for the assistant role.
Provide the following text for the model to classify and use the appropriate role: The price of the product is really fair given its features.

client = OpenAI(api_key="<OPENAI_API_TOKEN>")

response = client.chat.completions.create(
  model = "gpt-4o-mini",
  # Provide the examples as previous conversations
  messages = [{"role": "user",
  		     "content": "The product quality exceeded my expectations"},
              {"role": "assistant",
  		     "content": "1"},
              {"role": "user",
  		     "content": "I had a terrible experience with this product's customer service"},
              {"role": "assistant",
  		     "content": "-1"}, 
              # Provide the text for the model to classify
              {"role": "user",
  		     "content": "The price of the product is really fair given its features"}
             ],
  temperature = 0
)
print(response.choices[0].message.content)

---------------------


## Multi-step prompting
This lesson helps you understand how to break down complex tasks into manageable steps, which is essential for guiding models to produce accurate and coherent results. Mastering multi-step prompting enables you to design more effective interactions with language models for a variety of applications.


### Multi-step prompt to plan a trip

client = OpenAI(api_key="<OPENAI_API_TOKEN>")

# Create a prompt detailing steps to plan the trip
prompt = """make a plan for a beach vacation, which should include: four potential locations, each with some accommodation options, some activities, and an evaluation of the pros and cons."""

response = get_response(prompt)
print(response)



### Analyze solution correctness

client = OpenAI(api_key="<OPENAI_API_TOKEN>")

code = '''
def calculate_rectangle_area(length, width):
    area = length * width
    return area
'''

# Create a prompt that analyzes correctness of the code
prompt = f"""
     Analyze the correctness of the function delimited by triple backticks according to the following criteria:
      1- It should have correct syntax
      2- The function should receive only 2 inputs
      3- The function should return only one output
      ```{code}```
    """

response = get_response(prompt)
print(response)


----------------

client = OpenAI(api_key="<OPENAI_API_TOKEN>")

# Define the example 
example = """Q: Sum the even numbers in the following set: {9, 10, 13, 4, 2}.
             A: Even numbers: 10, 4, 2. Adding them: 10+4+2=16"""

# Define the question
question = """Q: Sum the even numbers in the following set: {15, 13, 82, 7, 14} 
             A:"""

# Create the final prompt
prompt = example + question
response = get_response(prompt)
print(response)


___________________-------------------------




### Exercise


Instructions

Create the self_consistency_instruction that allows the model to solve the problem with three experts and combine the results with a majority vote.
Create the final prompt by combining the self_consistency_instruction and the problem_to_solve


client = OpenAI(api_key="<OPENAI_API_TOKEN>")

# Create the self_consistency instruction
self_consistency_instruction = "solve the problem with three experts and combine the results with a majority vote. "

# Create the problem to solve
problem_to_solve = "If you own a store that sells laptops and mobile phones. You start your day with 50 devices in the store, out of which 60% are mobile phones. Throughout the day, three clients visited the store, each of them bought one mobile phone, and one of them bought additionally a laptop. Also, you added to your collection 10 laptops and 5 mobile phones. How many laptops and mobile phones do you have by the end of the day?"

# Create the final prompt
prompt = self_consistency_instruction + problem_to_solve

response = get_response(prompt)
print(response)



## Iterative prompt engineering and refinement
This lesson introduces techniques for refining prompts through experimentation, a key skill for improving the accuracy and relevance of language model outputs, especially as you develop more advanced AI applications.

### Exercise Iterative prompt engineering for standard prompts
You are a developer using prompt engineering techniques for your various tasks, and you want to carefully select the right language model. You wrote an initial prompt to know what are the top ten pre-trained language models out there. Now, your goal is to refine this prompt to generate a table presenting information on each model's name, release year and its owning company.


client = OpenAI(api_key="<OPENAI_API_TOKEN>")

# Refine the following prompt
prompt = """Give me the top 10 pre-trained language models.
 a table with three columns for the top ten pre-trained language models, listing the model name, release year, and owning company.

"""

response = get_response(prompt)
print(response)



### Exercise Iterative prompt engineering for few-shot prompts
You are currently working on a project at your content creation company. The project's objective is to develop a text classification model capable of accurately identifying and categorizing different emotions in text, such as happiness, sadness, and fear. In cases where the text does not contain any discernible emotion, you aim for the model to respond with "no explicit emotion."

You decided to use the provided few-shot prompt. However, you've noticed that "Time flies like an arrow" is being incorrectly classified as "surprise." Your objective now is to refine the prompt so that the model correctly classifies this particular example as "no explicit emotion."


client = OpenAI(api_key="<OPENAI_API_TOKEN>")

# Refine the following prompt
prompt = """
Receiving a promotion at work made me feel on top of the world -> Happiness
The movie's ending left me with a heavy feeling in my chest -> Sadness
Walking alone in the dark alley sent shivers down my spine -> Fear
____
____
They sat and ate their meal -> no explicit emotion
"""

response = get_response(prompt)
print(response)