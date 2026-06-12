from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv

load_dotenv()  #need to create a api key in .env for anthropic

model = ChatAnthropic(model='claude-3-5-sonnet-20241022') #here also u can set the temperature and max token output

result = model.invoke('What is the capital of India')

print(result.content)