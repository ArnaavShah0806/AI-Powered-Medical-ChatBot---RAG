from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
 
load_dotenv()  #same steps as other 2
 
model = ChatGoogleGenerativeAI(model='gemini-1.5-pro') #same as other 2

result = model.invoke('What is the capital of India')

print(result.content)