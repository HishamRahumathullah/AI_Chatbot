from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver
from typing import TypedDict, Sequence
import os
from dotenv import load_dotenv

load_dotenv()

# Step 1: Initialize LLM (same as before)
base_llm = HuggingFaceEndpoint(
    repo_id=os.getenv("model_name"),
    huggingfacehub_api_token=os.getenv("llama_key"),
    task="conversational",
    temperature=0.8,
    max_new_tokens=512,
)

llm = ChatHuggingFace(llm=base_llm)


# Step 2: Define State (what we track)
class ChatState(TypedDict):
    messages: Sequence[HumanMessage | AIMessage | SystemMessage]
    user_input: str


# Step 3: Define Nodes (processing steps)
def chatbot_node(state: ChatState):
    """The main chatbot logic"""
    # Get messages from state
    messages = state["messages"]

    # Add system message if first interaction
    if not messages:
        messages = [SystemMessage(content="You are a helpful assistant.")]

    # Add user input
    messages.append(HumanMessage(content=state["user_input"]))

    # Get AI response
    response = llm.invoke(messages)

    # Add AI message to history
    messages.append(AIMessage(content=response.content))

    # Return updated state
    return {"messages": messages}


# Step 4: Build the Graph
workflow = StateGraph(ChatState)

# Add nodes
workflow.add_node("chatbot", chatbot_node)

# Set entry point
workflow.set_entry_point("chatbot")

# Add edge (chatbot -> END)
workflow.add_edge("chatbot", END)

# Step 5: Add Memory (persistence)
memory = MemorySaver()

# Compile the graph
app = workflow.compile(checkpointer=memory)

# Step 6: Run the chatbot
print("🤖 LangGraph Chatbot Ready! Type 'exit' to quit.\n")

thread_id = "user_123"  # Unique conversation ID

while True:
    user_input = input("👤 You: ")
    if user_input.lower() == "exit":
        break

    # Run the graph
    result = app.invoke(
        {"user_input": user_input, "messages": []},
        config={"configurable": {"thread_id": thread_id}},
    )

    # Get last AI message
    last_message = result["messages"][-1]
    print(f"🤖 Bot: {last_message.content}\n")
