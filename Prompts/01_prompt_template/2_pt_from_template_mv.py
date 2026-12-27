
from common.config import llm
from langchain_core.prompts import PromptTemplate

prompt = PromptTemplate.from_template(
    """Generate the Interview Preparation Material for the topic {topic}
    Difficulty is {difficulty}
    Number of questions: {num_questions}
    Experience: {experience} years
    """
)

topic = input("Enter the Interview Topic: ")
difficulty = input("Enter the difficulty (Beginner, Intermediate, Advanced): ")
num_questions = input("Enter the number of questions: ")
experience = input("Enter the years of experience: ")


# prompt = prompt.partial(
#     role="Java Backend Developer",
#     difficulty="Intermediate",
#     language="English"
# )

# final_prompt = prompt.format(topic="Collections")

final_prompt = prompt.format(
    topic=topic,
    difficulty=difficulty,
    num_questions=num_questions,
    experience=experience
)


print(prompt.input_variables)

# result = llm.invoke(final_prompt)
# print(result.content)
