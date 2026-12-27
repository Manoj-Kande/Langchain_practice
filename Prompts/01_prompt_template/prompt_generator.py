from langchain_core.prompts import PromptTemplate

template = PromptTemplate.from_template(
    """Generate the Interview Preparation Material for the role {role} and the topic is {topic}
    Difficulty is {difficulty}
    and Language is {language}
    """
)

template.save("template.json")