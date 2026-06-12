from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model='gpt-4', temperature=1.5, max_completion_tokens=10)

result = model.invoke("What is Capital of India")

print(result.content)   #result.content gives u the desired answer....result gives the desired answer plus metadeta(no the case in LLm models)