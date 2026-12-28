from common.config import llm
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder

chat_history = []

# Create template once
chat_template = ChatPromptTemplate([
    ("system", "You are a {user_input_role} at a good organization."),
    MessagesPlaceholder(variable_name="chat_history"),
    ("human", "{user_query}")
])

while True:

    user_input_role = input("You (Role): ")

    if user_input_role.lower() == "exit":
        break

    user_query = input("You Query: ")

    # Format prompt dynamically
    prompt = chat_template.invoke({
        "user_input_role": user_input_role,
        "chat_history": chat_history,
        "user_query": user_query
    })

    # Send formatted messages to LLM
    result = llm.invoke(prompt)

    # Store conversation
    chat_history.append(HumanMessage(content=user_query))
    chat_history.append(AIMessage(content=result.content))

    print("AI:", result.content)










# chat_history = [
#     SystemMessage(content = "You are a helpful AI assistant")
# ]

# while True:
#     user_input = input("You : ")
#     chat_history.append(HumanMessage(content = user_input))
#     if user_input == "exit":
#         break
#     result = llm.invoke(chat_history)
#     chat_history.append(AIMessage(content = result.content))
#     print("AI : ", result.content)

# print(chat_history)