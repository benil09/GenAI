import random

# dummy llm class 
class LLM:
    def __init__(self):
        print("LLM created")

    def predict(self,input):
        response_list = [
            "Delhi is the capital of india",
            "IPL is a cricket league",
            "NodeJS is a javascript runtime environment",
            "React is a frontend framework",
            "Django is a backend framework"
        ]

        return {"text" : random.choice(response_list)}


llm = LLM()
print(llm.predict("hello"))