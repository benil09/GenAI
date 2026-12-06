from langchain_core.output_parsers import string
from langchain_openai import ChatOpenAI
from typing import TypedDict,Annotated
from enum import Enum
from dotenv import load_dotenv

load_dotenv();

model = ChatOpenAI(model="gpt-4o-mini", temperature=0)

class ReviewSentiment(Enum):
    POSITIVE = "positive"
    NEGATIVE = "negative"
    NEUTRAL = "neutral"

class Review(TypedDict):
    keyword:Annotated[list[str],"return keywords in lower case"]
    summary:Annotated[str,"return summary in short"]
    sentiment:Annotated[ReviewSentiment,"return sentiment"]
    rating:Annotated[float,"return rating as float if and only if the rating value  is more than 3"]

structured_model = model.with_structured_output(Review)
# print(structured_model)clear
res = structured_model.invoke(
    """
    The hardware is great , but the software feels bloated and full of bugs.
    There are too many pre-installed apps that can't be removed and the battery 
    life is not upto the mark.
    Also, the UI looks outdated compared to other brands. Hoping for software update to fix this.
    """
)

print(res['rating'])