from langchain_core.prompts import PromptTemplate

prompt = PromptTemplate.from_file(
    "interview.txt",
    encoding="utf-8"
)

print(prompt.input_variables)

final_prompt = prompt.format(
    topic="Java",
    difficulty="Intermediate",
    num_questions=10
)

print(final_prompt)