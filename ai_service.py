from ollama import Client

from pydantic import BaseModel


client = Client(host="http://localhost:11434")


def aiAnswering(transcript : str):
    user_message=transcript
    system_prompt = """
        you are an ai assistant ,give the ans of user's query carefully and correctly.
        give ans according to user's requirement.
        Give ans in a very concise way and to the point
        """
        
    message=[{"role":"system","content":system_prompt}]
    message.append({"role":"user","content":user_message})

    response = client.chat(
    model="llama3.2:3b",
    options={"temperature": 0},
    messages=message
    )
    result =response.message.content
    return result