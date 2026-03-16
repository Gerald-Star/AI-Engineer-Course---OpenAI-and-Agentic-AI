# Hugging Face


Running Hugging Face models
This lesson introduces how to perform inference with Hugging Face models, a key step in deploying AI solutions efficiently. Mastering this will help you make predictions faster and more effectively, whether on your own hardware or through cloud services.

### Transformers Pipeline

from transformers import pipeline


## Exercise Building a text generation pipeline
Hugging Face pipelines make it simple to use machine learning models for a variety of tasks. In this exercise, you'll build a text generation pipeline using the gpt2 model and customize the output by adjusting its parameters.

Feel free to experiment with different prompts in the pipeline, such as "What if …?", "How to …?", or any other creative idea you'd like to explore


from transformers import pipeline

gpt2_pipeline = pipeline(task="text-generation", model="openai-community/gpt2")

# Generate three text outputs with a maximum length of 10 tokens
results = gpt2_pipeline("What if AI", max_new_tokens=10, num_return_sequences=2)

for result in results:
    print(result['generated_text'])


------------------------------

### Inference providers
In some cases, you may lack the hardware to run Hugging Face models locally. Large-parameter LLMs, and image and video generation models in particular often require Graphics Processing Units (GPUs) to parallelize the computations. Hugging Face providers inference providers to outsource this hardware to third-party partners.

## Hugging Face Datasets
This lesson introduces you to datasets on Hugging Face, helping you find and prepare the right data for building effective AI models—an essential step in turning raw information into valuable insights.


working with datasets on the Hugging Face platform, focusing on how to find, inspect, load, and manipulate them. Here are the key points:

Finding Datasets: You discovered that Hugging Face Hub hosts a wide range of community-curated datasets across various tasks and domains. You can use filters to search for datasets by task, language, size, or license.
Inspecting Datasets: You learned how to use the load_dataset_builder function to inspect datasets before downloading them. This function allows you to view dataset metadata, such as descriptions and features, without loading the entire dataset into your environment. For example:
from datasets import load_dataset_builder
reviews_builder = load_dataset_builder("derenrich/wikidata-en-descriptions-small")
print(reviews_builder.info.features)
Loading Datasets: You found out how to load datasets using the load_dataset function, specifying parameters like split to download only parts of the dataset you need. This is useful for managing resources when working with large datasets.


### Manipulating Datasets: Finally, you explored how to filter and select data from datasets. Since Hugging Face datasets use Apache Arrow for efficient data storage and querying, you learned to use methods like .filter() and .select() for dataset manipulation.
Through these exercises, you gained a foundational understanding of how to work with datasets in Hugging Face, making it easier to start machine learning projects with a wide variety of data.


### Text classification
Building effective text classification skills will enable you to extract valuable insights from text data, which is essential for applications like sentiment analysis and content moderation. This lesson will help you understand how to categorize and interpret text in real-world scenarios.


### Grammatical Correctness

Create a pipeline for the task text-classification and use the model "abdulmatinomotoso/English_Grammar_Checker", saving the pipeline as grammar_checker.

# Create a pipeline for grammar checking
grammar_checker = pipeline(
  task="text-classification", 
  model="abdulmatinomotoso/English_Grammar_Checker"
)

# Check grammar of the input text
output = grammar_checker("I will walk dog")
print(output)


##### Create a text classification QNLI pipeline using the model "cross-encoder/qnli-electra-base" and save as classifier.
Use this classifier to determine if the text provides enough information to answer the question.


# Create the pipeline
classifier = pipeline(task="text-classification", model="cross-encoder/qnli-electra-base")

# Predict the output
output = classifier("Where is the capital of France?, Brittany is known for its stunning coastline.")

print(output)



##### Dynamic category assignment
Dynamic category assignment enables a model to classify text into predefined categories, even without prior training for those categories.

Using Hugging Face’s pipeline() for the zero-shot-classification task, provide the text and predefined categories to identify the best match.

Build a classifier to predict the label for the input text, which is a news headline already loaded for you.

The pipelines from the transformers library is preloaded for your convenience.



text = "AI-powered robots assist in complex brain surgeries with precision."

# Create the pipeline
classifier = pipeline(task="zero-shot-classification", model="facebook/bart-large-mnli")

# Create the categories list
categories = ["politics", "science", "sports"]

# Predict the output
output = classifier(text, categories)

# Print the top label and its score
print(f"Top Label: {output['labels'][0]} with score: {output['scores'][0]}")



---------------

### Text summarization
Building pipelines with Hugging Face enables you to efficiently process and analyze text data, a key step in deploying real-world AI solutions. This lesson will help you understand how to create effective workflows for natural language tasks.


### Exercise Summarizing long text
Summarization reduces large text into manageable content, helping readers quickly grasp key points from lengthy articles or documents.

There are two main types: extractive, which selects key sentences from the original text, and abstractive, which generates new sentences summarizing main ideas.

In this exercise, you’ll create an abstractive summarization pipeline using Hugging Face's pipeline() function and the cnicu/t5-small-booksum model. You’ll summarize text from a Wikipedia page on Greece, comparing the abstractive model's rephrased output to the original.


# Create the summarization pipeline
summarizer = pipeline(task="summarization", model="cnicu/t5-small-booksum")

# Summarize the text
summary_text = summarizer(original_text)

# Compare the length
print(f"Original text length: {len(original_text)}")
print(f"Summary length: {len(summary_text[0]['summary_text'])}")


##### Adjusting the summary length
The pipeline() function, has two important parameters: min_new_tokens and max_new_tokens. These are useful for adjusting the length of the resulting summary text to be short, longer, or within a certain number of words. You might want to do this if there are space constraints (i.e., small storage), to enhance readability, or improve the quality of the summary.


# Generate a summary of original_text between 1 and 10 tokens
short_summarizer = pipeline(task="summarization", model="cnicu/t5-small-booksum", min_new_tokens=1, max_new_tokens=10)

short_summary_text = short_summarizer(original_text)

print(short_summary_text[0]["summary_text"])


-----------------------


# Repeat for a summary between 50 and 150 tokens
long_summarizer = pipeline(task="summarization", model="cnicu/t5-small-booksum", min_new_tokens=50, max_new_tokens=150)

long_summary_text = long_summarizer(original_text)

# Print the long summary
print(long_summary_text[0]["summary_text"])


### Auto Models and Tokenizers
Building pipelines with Hugging Face empowers you to customize and control your AI workflows, essential for tackling complex or specialized tasks in natural language processing. This lesson will help you gain the skills to handle models and tokenizers more flexibly, advancing your AI projects.


### Tokenizing text with AutoTokenizer
AutoTokenizers simplify text preparation by automatically handling cleaning, normalization, and tokenization. They ensure the text is processed just as the model expects.

In this exercise, explore how AutoTokenizer transforms text into tokens ready for machine learning tasks.

# Import necessary library for tokenization
from transformers import AutoTokenizer

# Load the tokenizer
tokenizer = AutoTokenizer.from_pretrained("distilbert-base-uncased-finetuned-sst-2-english")

# Split input text into tokens
tokens = tokenizer.tokenize("AI: Making robots smarter and humans lazier!")

# Display the tokenized output
print(f"Tokenized output: {tokens}")

---------------------------------------------

### Using AutoClasses
You’ve seen how tokenizers work and explored their role in preparing text for models. Now, let’s take it a step further by combining AutoModels and AutoTokenizers with the pipeline() function. It's a nice balance of control and convenience.

Continue with the sentiment analysis task and combine AutoClasses with the pipeline module.

AutoModelForSequenceClassification, AutoTokenizer and pipeline from the transformers library have already been imported for you.



# Download the model and tokenizer
my_model = AutoModelForSequenceClassification.from_pretrained("distilbert-base-uncased-finetuned-sst-2-english")
my_tokenizer = AutoTokenizer.from_pretrained("distilbert-base-uncased-finetuned-sst-2-english")

# Create the pipeline
my_pipeline = pipeline(task="sentiment-analysis", model=my_model, tokenizer=my_tokenizer)

# Predict the sentiment
output = my_pipeline("This course is pretty good, I guess.")
print(f"Sentiment using AutoClasses: {output[0]['label']}")



------------------------------------------

#### Document Q&A
Building pipelines with Hugging Face enables you to efficiently extract insights from text documents, a vital skill for automating data analysis and improving decision-making across industries. This lesson will help you understand how to set up and use question-answering models to work with real-world documents.

#### Extracting text with PyPDF
PyPDF lets us extract text from PDFs, making it easy to work with multi-page documents like policy files.

In this exercise, you’ll load the US_Employee_Policy.pdf, extract its content page by page, and combine it into a single string, preparing the text for a question-answering pipeline.

from pypdf import PdfReader

# Extract text from the PDF
reader = PdfReader("US_Employee_Policy.pdf")

# Extract text from all pages
document_text = ""
for page in reader.pages: 
    document_text += page.extract_text()

print(document_text)


##### Building a Q&A pipeline
In the previous exercise, we extracted text from a multi-page document using PyPDF and prepared it as a single string.

Now, you’ll build a question-answering pipeline using Hugging Face to retrieve specific answers from the document.

Both the pipeline module and document_text have been preloaded for you.



# Load the question-answering pipeline
qa_pipeline = pipeline(task="question-answering", model="distilbert-base-cased-distilled-squad")

question = "What is the notice period for resignation?"

# Get the answer from the QA pipeline
result = qa_pipeline(question=question, context=document_text)

# Print the answer
print(f"Answer: {result['answer']}")