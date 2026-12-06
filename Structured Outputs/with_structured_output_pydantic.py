from langchain_openai import ChatOpenAI
from typing import Optional
from enum import Enum
from dotenv import load_dotenv
from pydantic import BaseModel, Field

load_dotenv()

model = ChatOpenAI(model="gpt-4o-mini", temperature=0)

class ReviewSentiment(Enum):
    POSITIVE = "positive"
    NEGATIVE = "negative"
    NEUTRAL = "neutral"

class Review(BaseModel):
    name:Optional[str] = Field(description = "reviewer name")
    keyword:list[str] = Field(description = "list of keywords")
    summary:str = Field(description = "return summary in short")
    sentiment:ReviewSentiment = Field(description = "sentiment of the review")
    rating:float = Field(description = "rating of the review")

structured_model = model.with_structured_output(Review)
# print(structured_model)clear
res = structured_model.invoke(
    """
    The hardware is great , but the software feels bloated and full of bugs.
    There are too many pre-installed apps that can't be removed and the battery 
    life is not upto the mark.
    Also, the UI looks outdated compared to other brands. Hoping for software update to fix this.

    -By Nilkamal Patel
    """
)

print(type(res))
print(res.sentiment.value)
print(res)