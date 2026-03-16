# STRUCTURE AN API CALL

## How to specify an OPENAI API CALL
This is specifying the client, role, model and content

## Component of an OpenAI API Request - YOUTUBE
# Create the OpenAI client
client = OpenAI(api_key="<OPENAI_API_TOKEN>")

# Create the request
response = client.chat.completions.create(
  model="gpt-4o-mini",
  messages=[
   {"role": "user", "content": "I have these notes with book titles and authors: New releases this week! The Beholders by Hester Musson, The Mystery Guest by Nita Prose. Please organize the titles and authors in a json file."}
  ],
  # Specify the response format
  response_format={"type": "json_object"}
)

# Print the response
print(response.choices[0].message.content)



### Authenication Error


client = OpenAI(api_key="<OPENAI_API_TOKEN>")

# Use the try statement
try: 
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[message]
    )
    # Print the response
    print(response.choices[0].message.content)
# Use the except statement
except openai.AuthenticationError as e:
    print("Please double check your authentication key and try again, the one provided is not valid.")


Let's break down the solution...

Overview

This solution safely attempts to make a request to the OpenAI API and prints the response if successful. If an authentication error occurs, it catches the error and prints a helpful message.

Step-by-step breakdown

The code uses a try-except block to handle potential errors when making the API request.
Inside the try block, it calls the API with the provided message and prints the content of the response:
print(response.choices[0].message.content)
If an authentication error (such as an invalid API key) occurs, the except block catches it and prints a clear message to the user:
except openai.AuthenticationError as e:
    print("Please double check your authentication key and try again, the one provided is not valid.")
Why this solves the exercise

The solution meets all requirements: it uses try to attempt the API call, prints the response if successful, and uses except to handle and report authentication errors. This ensures the program behaves correctly and provides helpful feedback in case of issues.