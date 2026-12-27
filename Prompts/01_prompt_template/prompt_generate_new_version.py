from pathlib import Path

from langchain_core.load import dumps, loads
from langchain_core.prompts import PromptTemplate

from common.config import llm

# Keeps the file next to this script, wherever you run it from
PROMPT_FILE = Path(__file__).resolve().parent / "prompts.json"


def create_template() -> PromptTemplate:
    return PromptTemplate.from_template(
        """You are a senior technical interviewer.

Create interview preparation material using these details:
- Role: {role}
- Topic: {topic}
- Difficulty: {difficulty}
- Programming language: {language}
- Candidate experience: {experience} years
- Number of questions: {num_questions}

Structure the answer as follows:
1. Concept overview: explain {topic} in simple terms.
2. Real-world example: show where a {role} would use it.
3. Code example: write working {language} code with comments.
4. Interview questions: give {num_questions} questions with answers.
5. Common mistakes: list what candidates usually get wrong.
6. Revision notes: summarise the key points.

Match the depth to the difficulty and experience level.
"""
    )


def get_template() -> PromptTemplate:
    if PROMPT_FILE.exists():
        print("Loading saved template...")
        text = PROMPT_FILE.read_text(encoding="utf-8")
        return loads(text, allowed_objects=[PromptTemplate])

    print("prompts.json not found, creating it...")
    template = create_template()
    PROMPT_FILE.write_text(dumps(template, pretty=True), encoding="utf-8")
    return template


def ask(label: str, default: str) -> str:
    return input(f"{label} [{default}]: ").strip() or default


def main():
    template = get_template()

    values = {
        "role": ask("Role", "Backend Developer"),
        "topic": ask("Topic", "REST APIs"),
        "difficulty": ask("Difficulty", "Intermediate"),
        "language": ask("Language", "Python"),
        "experience": ask("Years of experience", "2"),
        "num_questions": ask("Number of questions", "5"),
    }

    prompt = template.invoke(values)
    result = llm.invoke(prompt)
    print(result.text)


if __name__ == "__main__":
    main()