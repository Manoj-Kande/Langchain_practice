from langchain_core.prompts import PromptTemplate,load_prompt

template = load_prompt("template.json")

topic = input("Enter the Interview Topic: ")
difficulty = input("Enter the difficulty (Beginner, Intermediate, Advanced): ")
language = input("Enter the Language: ")
role = input("Enter the Role: ")


final_prompt = template.invoke({
    "topic" : topic,
    "difficulty" : difficulty,
    "language" : language,
    "role" : role
})
