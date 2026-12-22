from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()
model = ChatOpenAI(model = "",temperaure = 0.5) #creativity of model 
result = model.invoke("what is the Capital of india")
print(result.content)

