from dotenv import load_dotenv

load_dotenv()

from langchain.chat_models import init_chat_model
from langchain_core.messages import AIMessage,  SystemMessage, HumanMessage

model = init_chat_model(model="groq:qwen/qwen3.8-27b")

messages = [
    SystemMessage("You are a funny AI agent")
]


print("-------Welcome type 0 to exist the chat--------")

while True:
    
    prompt = input("You :")
    messages.append(HumanMessage(content=prompt))
    
    if prompt =="0":
        break
    
    response = model.invoke(messages)
    messages.append(AIMessage(content=response.content))

    print("Bot: ", response.content)