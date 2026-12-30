from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
import os
from langchain_core.output_parsers import StrOutputParser

load_dotenv()


prompt = PromptTemplate(
    template = "Generate 5 intresting facts about {topic}",
    input_variables = ["topic"]
)

model = ChatGroq(
    model = os.getenv("GROQ_OPENAI_MODEL"),
    api_key = os.getenv("GROQ_API_KEY")

)


parser = StrOutputParser()


# LCEL --> Langchain expression Language.

chain = prompt | model | parser

result = chain.invoke({
    "topic" : "Cricket"
})

print("result = " , result)

# ...  To Print the chain  ...
chain.get_graph().print_ascii()