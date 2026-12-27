
from common.config import llm
from langchain_core.prompts import PromptTemplate

prompt = PromptTemplate.from_template(
    """Generate the Interview Preparation Material for the role {role} and the topic is {topic}
    Difficulty is {difficulty}
    and Language is {language}
    """
)

topic = input("Enter the Interview Topic: ")

prompt = prompt.partial(
    role="Java Backend Developer",
    difficulty="Intermediate",
    language="English"
)

final_prompt = prompt.format(topic="Collections")




print(prompt.input_variables)

# result = llm.invoke(final_prompt)
# print(result.content)
