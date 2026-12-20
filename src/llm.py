import os
from langchain_nvidia_ai_endpoints import ChatNVIDIA

from config import settings
from schema import Messages

class LLM:

    def __init__(self):
        self.client = ChatNVIDIA(
            base_url=settings.llm.base_url,
            model=settings.llm.model,
            nvidia_api_key=settings.llm.nvidia_api_key.get_secret_value(),
            temperature=settings.llm.tempreture,
            max_completion_tokens=settings.llm.max_completion_tokens
        )

        self.system_prompt = Messages(role="system", content="You are helpful assistant. Be respectful and helpful. Provide answers in markdown and structured format if required.")

    def build_messages(self, message):
        return [
            self.system_prompt.model_dump(),
            Messages(role="user", content=message).model_dump(),
        ]
    
    def invoke(self, message):
        messages = self.build_messages(message)
        response = self.client.invoke(messages)
        return response.content

    def stream(self, message):
       messages = self.build_messages(message)
       for chunk in self.client.stream(messages):
            if chunk.content:
                yield f"data: {chunk.content}\n\n"
       yield "data: [done]"

llm = LLM()
    

    