from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import Runnable

import os

from langchain_core.prompts import PromptTemplate

load_dotenv()

prompt1 = PromptTemplate(
    template = "Genrate a detailed report on {topic}",
    input_variables = ["topic"] 
)

prompt2 = PromptTemplate(
    template = "Generate a 5 pointer summary from the following \n {text}",
    input_variables = ["text"]
)

model = ChatGroq(
    model = os.getenv("GROQ_OPENAI_MODEL"),
    api_key = os.getenv("GROQ_API_KEY")

)




parser = StrOutputParser()

chain : Runnable  = prompt1 | model | parser | prompt2 | model | parser


result = chain.invoke({
    "topic" : "F1 car race"
})


print(result)

chain.get_graph().print_ascii()

# chain.get_graph().print_ascii()
