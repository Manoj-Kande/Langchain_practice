from langchain_core.messages import SystemMessage,HumanMessage,AIMessage

from common.config import llm

messages = [
    SystemMessage(content = "You are a helpful assistant"),
    HumanMessage(content = "Tell me about langchain")
]

result = llm.invoke(messages)

messages.append(AIMessage(content = result.content))

print(messages)