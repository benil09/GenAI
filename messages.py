from langchain_core.messages import HumanMessage, SystemMessage,AIMessage
from langchain_openai import ChatOpenAI

model = ChatOpenAI(
    model_name="gpt-4o",
    temperature=0
)

history = []
while True:
    user_input = input("You: ")
    if user_input == "exit":
        break
    history.append(HumanMessage(content=user_input))
    response = model.invoke(history)
    history.append(response)
    print("AI:", response.content)