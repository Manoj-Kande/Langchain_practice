from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import Runnable
from langchain_core.runnables import RunnableParallel


import os

from langchain_core.prompts import PromptTemplate

load_dotenv()



model1 = ChatGroq(
    model = os.getenv("GROQ_OPENAI_MODEL"),
    api_key = os.getenv("GROQ_API_KEY")
)

model2 = ChatGroq(
    model = "openai/gpt-oss-120b",
    api_key = os.getenv("GROQ_API_KEY")
)


prompt1 = PromptTemplate(
    template = "Generate short and simple notes from the following text \n {text}",
    input_variables = ["text"]
)

prompt2 = PromptTemplate(
    template = "Generate 5 short question answers from the following text \n {text}",
    input_variables = ["text"]
)


prompt3 = PromptTemplate(
    template = "Merge the provided notes and quiz into a single document\n notes ->{notes} and quiz -> {quiz}",
    input_variables = ["notes","quiz"]
)

parser = StrOutputParser()


parllel_chain = RunnableParallel({
    "notes" : prompt1 | model1 | parser,
    "quiz" : prompt2 | model2 | parser
})


merge_chain = prompt3 | model1 | parser

chain : Runnable= parllel_chain | merge_chain

text = """
Cricket is a bat-and-ball game played between two teams of eleven players.
The match takes place on a large field, with a 22-yard pitch at its centre.
At each end of the pitch is a wicket, made of three stumps and two bails.

One team bats and tries to score runs, while the other bowls and fields.
A batter can score by running between the wickets, or by hitting the ball
to the boundary for four or six runs. The fielding side tries to dismiss
batters in several ways, such as bowled, caught, run out, stumped, or
leg before wicket (LBW). An innings usually ends when ten wickets fall
or the allotted overs are completed.

There are three main international formats. Test matches last up to five
days, One Day Internationals have 50 overs per side, and Twenty20 matches
have 20 overs per side. The International Cricket Council (ICC) governs
the sport worldwide. Cricket is especially popular in India, Australia,
England, Pakistan, South Africa, and New Zealand.
"""

result = chain.invoke({
    "text" : text,
})

print(result)


chain.get_graph().print_ascii()