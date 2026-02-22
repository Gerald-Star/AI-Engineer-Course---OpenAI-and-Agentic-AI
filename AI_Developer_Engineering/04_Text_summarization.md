# Text summarization and expansion
This lesson introduces techniques for effectively summarizing and expanding text, which are essential skills for streamlining communication and extracting insights in business contexts. Mastering these will help you make the most of language models in real-world applications.



### Exercise Market research report summarization
A market research firm needs to analyze and summarize lengthy reports on market trends and customer behavior. They want to know how AI and data privacy are shaping the market and how they're affecting customers. You are provided with a report string about markets trends and how they're affecting customer behavior. Your goal is to craft a prompt to summarize it while focusing on aspects related to AI and data privacy to see their effect on customers.


Craft a prompt that summarizes the report (formatted using f-string) in maximum five sentences, while focusing on aspects related to AI and data privacy .


client = OpenAI(api_key="<OPENAI_API_TOKEN>")


# Craft a prompt to summarize the report
prompt = """Summarize this report in maximum five sentences while focusing on aspects related to AI and data privacy .

``` {report}``` """

response = get_response(prompt)

print("Summarized report: \n", response)



### Exercise  Craft a prompt that expands the product_description pre-loaded string, and writes a one paragraph comprehensive overview capturing the key information of the product: unique features, benefits, and potential applications.

client = OpenAI(api_key="<OPENAI_API_TOKEN>")

 
# Craft a prompt to expand the product's description
prompt = f"""writes a one paragraph comprehensive overview capturing the key information of the product: unique features, benefits, and potential applications. ```  {product_description} ```
"""

response = get_response(prompt)

print("Original description: \n", product_description)
print("Expanded description: \n", response)



## Text transformation
This lesson introduces text transformation techniques that enable you to adapt and improve written content for various business needs, making your communication more effective and tailored to your audience. Mastering these skills helps you leverage language models to streamline tasks like translation, tone adjustment, and editing.


### Exercise Translation for multilingual communication
A multinational company wants to expand its reach to more international markets. They need a language translation solution to convert their product descriptions and marketing materials into multiple languages. These will then be verified before being published.

Your task is to design a prompt that translates text from one language to multiple other languages, facilitating effective communication with customers worldwide. Y

Craft a prompt that translates the marketing_message from English to French, Spanish, and Japanese.


client = OpenAI(api_key="<OPENAI_API_TOKEN>")

# Craft a prompt that translates
prompt =f"""translates the marketing message from English to French, Spanish, and Japanese. ```  { marketing_message} ``` """
 
response = get_response(prompt)

print("English:", marketing_message)
print(response)



### Exercise Tone adjustment for email marketing
An e-commerce company regularly conducts email marketing campaigns to promote its products, inform customers about new arrivals, and offer exclusive deals. The company has a hypothesis that its current strategy is too informal and wants to test out how tone adjustment to their emails could help boost customer engagement.

Your task is to craft a prompt that can effectively transform the tone of marketing emails. You will apply your prompt on the sample_email provided.

client = OpenAI(api_key="<OPENAI_API_TOKEN>")

# Craft a prompt to change the email's tone
prompt = f"""transforms the sample email by changing its tone to be professional, positive, and user-centric.```{sample_email}```
"""

response = get_response(prompt)

print("Before transformation: \n", sample_email)
print("After transformation: \n", response)



### Exercise

client = OpenAI(api_key="<OPENAI_API_TOKEN>")

# Craft a prompt to transform the text
prompt =f"""craft a multi-step prompt that proofread the message and then adjusts its tone to be formal and friendly.```{text}```"""

response = get_response(prompt)

print("Before transformation:\n", text)
print("After transformation:\n", response)


## Text analysis
This lesson focuses on analyzing text to extract meaningful insights, a key skill for understanding customer feedback or automating information extraction in your work. Building these capabilities will help you turn unstructured text into valuable data.


### Exercise
client = OpenAI(api_key="<OPENAI_API_TOKEN>")

# Craft a prompt to classify the ticket
prompt = f"""Classifies the ticket as technical issue, billing inquiry, or product feedback, without providing anything else in the response```{ticket} ```
"""

response = get_response(prompt)

print("Ticket: ", ticket)
print("Class: ", response)


### Exercise Customer support ticket analysis
The customer support team receive tickets through various channels, such as email, chat, and social media. The company wants to automatically extract key entities to categorize and prioritize the tickets appropriately. Your job is to craft a few-shot prompt that helps them achieve that.

You have three sample tickets (ticket_1, ticket_2, and ticket_3) and their corresponding entities (entities_1, entities_2, and entities_3) to inform the model on what to look for and how to display it. You need the model to extract entities from the new ticket_4 string.


client = OpenAI(api_key="<OPENAI_API_TOKEN>")

# Craft a few-shot prompt to get the ticket's entities
prompt =f"""Craft a few-shot prompt that uses three tickets and corresponding entities, to extract entities from the new ticket.

ticket_1  = entities_1,
ticket_2 = entities_2,
ticket_3 = entities_3


```{ticket_4} ```

"""

response = get_response(prompt)

print("Ticket: \n", ticket_4)
print("Entities: \n", response)


## Code generation and explanation
This lesson focuses on creating and explaining code snippets, a key skill for turning ideas into working software solutions and understanding how programs operate behind the scenes. Mastering this will help you communicate your solutions more effectively and troubleshoot issues more efficiently.


### Text Classification  and Entity Extraction

the application of prompt engineering in text analysis, focusing on text classification and entity extraction. Text analysis involves examining text to derive meaningful information, crucial for businesses to understand customer feedback, classify inquiries, and extract relevant data for decision-making.

Text Classification: You discovered how to categorize text into predefined classes, such as sentiment analysis, where text is classified as positive, negative, or neutral. The importance of specifying classification categories in the prompt was emphasized to improve accuracy. For example, when classifying a smartwatch review's sentiment, you would craft a prompt that asks the model to classify the sentiment as positive, negative, or neutral, expecting a one-word response.

Entity Extraction: You explored how to extract specific entities like names, places, and dates from text. Effective entity extraction requires specifying the entities and the output format. An example involved extracting product name, display size, and camera resolution from a product description, formatting the response as an unordered list.

Additionally, you practiced crafting prompts for a customer support scenario, where you classified tickets into categories such as technical issues, billing inquiries, or product feedback. You also worked on extracting key entities from customer support tickets using a few-shot prompt approach to inform the model of the desired output format.

# Craft a prompt to classify the ticket
prompt = f"""Classify the ticket delimited by triple backticks as technical issue, billing inquiry, or product feedback. Your response should just contain the class and nothing else.
 ```{ticket}```"""
This exercise demonstrated the power of prompt engineering in making AI models understand and execute specific text analysis tasks, highlighting its potential in enhancing business operations and customer service.



### Code generation and explanation

This lesson focuses on creating and explaining code snippets, a key skill for turning ideas into working software solutions and understanding how algorithms operate in real-world applications.


client = OpenAI(api_key="<OPENAI_API_TOKEN>")

# Craft a prompt that asks the model for the function
prompt = f"""write a Python function that receives a list of 12 floats representing monthly sales data as input and, returns the month with the highest sales value as output.

"""

response = get_response(prompt)
print(response)


#### Input-output examples for code generation
You work as a project manager and need to estimate the time it will take to complete different projects. Your task is to develop a Python function that can predict the estimated completion time for a project based on historical data. You are given a set of examples in the examples string where different factors are associated with project completion time. 

client = OpenAI(api_key="<OPENAI_API_TOKEN>")

examples="""input = [10, 5, 8] -> output = 23
input = [5, 2, 4] -> output = 11
input = [2, 1, 3] -> output = 6
input = [8, 4, 6] -> output = 18
"""

# Craft a prompt that asks the model for the function
prompt =f"""infer the Python function that maps the inputs to the outputs in the provided examples```{examples} ```

"""

response = get_response(prompt)
print(response)


### Exercise

Modifying code with multi-step prompts
You are a home improvement contractor specializing in flooring installations. You need to develop a Python function that calculates the area and perimeter of a rectangular floor in a room to help you determine the amount of flooring material required for the project.

client = OpenAI(api_key="<OPENAI_API_TOKEN>")

function = """def calculate_area_rectangular_floor(width, length):
					return width*length"""

# Craft a multi-step prompt that asks the model to adjust the function
prompt =f"""modify the function according to the specified requirements: test if the inputs to the functions are positive, and if not, display appropriate error messages, otherwise return the area and perimeter of the rectangle.````  {function}```
"""

response = get_response(prompt)
print(response)


-------------------

client = OpenAI(api_key="<OPENAI_API_TOKEN>")

# Craft a chain-of-thought prompt that asks the model to explain what the function does
prompt =f"""Using chain-of-thought explain the provided function step-by-step
```{function} ```
"""
 
response = get_response(prompt)
print(response)