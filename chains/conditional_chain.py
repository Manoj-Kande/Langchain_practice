from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import Runnable, RunnableBranch, RunnableLambda
from langchain_core.output_parsers import StrOutputParser
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
from typing import Literal




from dotenv import load_dotenv
import os



load_dotenv()

model = ChatGroq(
    model = "openai/gpt-oss-120b",
    api_key = os.getenv("GROQ_API_KEY")
)


parser = StrOutputParser()


class Feedback(BaseModel):
    sentiment : Literal['positive' , 'negative'] = Field(description = "Give the sentiment of the feedback")


parser2 = PydanticOutputParser(pydantic_object = Feedback)

prompt1 = PromptTemplate(
    template = "Classify the sentiment of the following feedback text into positive or negative \n {feedback} \n {format_instructions}",
    input_variables = ["feedback"],
    partial_variables = {"format_instructions" : parser2.get_format_instructions()}
)

classifier_chain = prompt1 | model | parser2


# result = classifier_chain.invoke({
#     "feedback" : "This is a wonderful smart phone"
# }).sentiment

# print(result)



# branch_chain = RunnableBranch(
#    so we will give the condition here and iff the condition is true then the given chain will execute
#   If no chain is executed then default will get executed
#   we write tuples so like tuple(condition_on_which_chain_should_get_activate ,  chain)
    # (condition1 , chain1),
    # ...
    # default chain
# )

prompt2 = PromptTemplate(
    template = "write an appropriate response to this positive feedback \n  {feedback}",
    input_variables = ["feedback"]
)

prompt3 = PromptTemplate(
    template = "write an appropriate response to this negative feedback \n  {feedback}",
    input_variables = ["feedback"]
)

branch_chain = RunnableBranch(
    (lambda x : x.sentiment == "positive", prompt2 | model | parser),
    (lambda x : x.sentiment == "negative", prompt3 | model | parser),
    RunnableLambda(lambda x : "Could not found sentiment")
)


# def is_positive(x):
#     return x.sentiment == "positive"

# def is_negative(x):
#     return x.sentiment == "negative"

# def not_found(x):
#     return "Could not find sentiment"

# branch_chain = RunnableBranch(
#     (is_positive, prompt2 | model | parser),
#     (is_negative, prompt3 | model | parser),
#     not_found
# )

chain = classifier_chain | branch_chain

result = chain.invoke({
    "feedback" : "This is a really a good  phone"
})

print(result)

chain.get_graph().print_ascii()
