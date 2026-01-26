from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.messages import HumanMessage ,SystemMessage
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationChain
import os
from dotenv import load_dotenv


load_dotenv()

base_llm = HuggingFaceEndpoint(
    repo_id=os.getenv("model_name"),
    huggingfacehub_api_token=os.getenv("llama_key"),
    task="text-generation",
    temperature=0.8
         )
llm = ChatHuggingFace(llm=base_llm)

def response_generator(messages):
       
    response = llm.invoke(messages)
    return response


messages = [
   SystemMessage(content="This is a friendly chatbot."),
   HumanMessage(content="Hello, How are you")
   ]

memory = ConversationBufferMemory(return_message=True)

conversation = ConversationChain(llm=llm, memory=memory,verbose=True)
 
print("🤖 Chatbot: Hello! I'm your AI assistant. Type 'exit' to quit.")
print("-" * 50)

while True:
    user_input = input("  You  : ")
    if user_input.lower() == 'exit' or user_input.lower() == 'quit':
        print("🤖 Chatbot: Goodbye!")
        print("-" * 50)
        break       
    
    respnse = conversation.predict(input=user_input)
    print(f"🤖   Chatbot :   {respnse}")
    print("-" * 50)
    
     



