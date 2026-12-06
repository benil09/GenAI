from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage,AIMessage



load_dotenv()

model = ChatOpenAI(
    model_name="gpt-4o",
    temperature=0
)

chat_history = [
    SystemMessage(content="You are a helpful AI doctor assistant "),
]

while True:
    user_input = input("You: ")
    chat_history.append(HumanMessage(content=user_input))
    if user_input == "exit":
        break
    response = model.invoke(chat_history)
    chat_history.append(AIMessage(content=response.content))
    print("AI:", response.content)
    
print(chat_history)
