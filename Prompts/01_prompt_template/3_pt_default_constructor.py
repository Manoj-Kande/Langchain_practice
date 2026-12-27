from common.config import llm

from langchain_core.prompts import PromptTemplate

partial_variables = {
        "difficulty": "Intermediate",
    }

prompt = PromptTemplate(
    template = """Generate the Interview Preparation Material for the topic {topic}
        Difficulty is {difficulty}
        Number of questions: {num_questions}
        Experience: {experience} years
    """,
    input_variables = ["topic", "difficulty", "num_questions", "experience"],
    validate_template = False,
    partial_variables = partial_variables
)


topic = input("Enter the Interview Topic: ")
difficulty = input("Enter the difficulty (Beginner, Intermediate, Advanced): ")
num_questions = input("Enter the number of questions: ")
experience = input("Enter the years of experience: ")


final_prompt = prompt.invoke({
    "topic" : topic,
    "difficulty" : difficulty,
    "num_questions" : num_questions,
    "experience" : experience
})



# final_prompt = prompt.format(
#     topic = "dsa",
#     difficulty = "hard",
#     num_questions = 1,
#     experience = 2
# )

# print("final_prompt = " , final_prompt.to_string())
# print("final_prompt = " , final_prompt)
# print("final_prompt = " , final_prompt.text)
print(type(final_prompt))
print(prompt.input_variables)