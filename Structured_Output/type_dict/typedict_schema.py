from typing import TypedDict

class Person(TypedDict):
    name : str
    age : int


#  Even iff we give the age as the str there wont be any errors.
# TypedDict is used just for the suggestions.. It wont strictly validate the data.


new_person : Person = {
    "name" : "Manoj kande",
    "age" :  21
}

print(new_person)