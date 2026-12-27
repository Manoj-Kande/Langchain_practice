from common.config import llm
from langchain_core.prompts import PromptTemplate

# 1. Create prompt template
prompt = PromptTemplate.from_template(
    """
    Explain {topic}.

    Include:
    1. Detailed explanation
    2. Real-world example
    3. Code example
    4. Common interview questions
    """
)

# 2. Get user input
topic = input("Enter the topic: ")

# 3. Format the prompt
final_prompt = prompt.format(topic=topic)

# 4. Invoke LLM
result = llm.invoke(final_prompt)

# 5. Display response
print(result.content)