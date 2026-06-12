from langchain_openai import OpenAI
from dotenv import load_dotenv

load_dotenv() # need to create .env and store the api key of open ai 

llm = OpenAI(model='gpt-3.5-turbo-instruct')

result = llm.invoke("What is the capital of India") #invoke method very improtant in langchain

print(result)