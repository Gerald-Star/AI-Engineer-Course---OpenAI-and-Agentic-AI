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

