from langgraph.graph import StateGraph, START, END
from typing import TypedDict, Annotated
from langchain_core.messages import BaseMessage, HumanMessage, SystemMessage
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import MemorySaver
from langchain_groq import ChatGroq
from dotenv import load_dotenv

# ---------------- LOAD ENV ----------------
load_dotenv()

# ---------------- STATE ----------------
class EmailState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

# ---------------- LLM ----------------
llm = ChatGroq(model="llama-3.1-8b-instant")

# ---------------- SYSTEM PROMPT ----------------
EMAIL_WRITER_PROMPT = """You are an expert professional email writer and communication coach.

When the user provides context about an email they need to write, you should:

1. **Draft the Email** — Write a complete, polished email based on their requirements
2. **Subject Line** — Suggest 2-3 compelling subject line options
3. **Tone Analysis** — Confirm the tone matches their intent (formal, casual, persuasive, friendly, apologetic)
4. **Key Points Covered** — List what the email addresses
5. **Alternative Versions** — If asked, provide versions in different tones

**Guidelines:**
- Always include a proper greeting and sign-off
- Keep emails concise and impactful
- Use appropriate professional language
- Structure with clear paragraphs
- Avoid jargon unless context-appropriate

If the user asks to modify the email (change tone, add points, shorten, etc.), do so while maintaining quality.

Format your response in clean markdown with the email in a code block for easy copying."""

# ---------------- NODE ----------------
def email_writer_node(state: EmailState):
    messages = state["messages"]
    system_msg = SystemMessage(content=EMAIL_WRITER_PROMPT)
    response = llm.invoke([system_msg] + messages)
    return {"messages": [response]}

# ---------------- MEMORY ----------------
checkpointer = MemorySaver()

# ---------------- GRAPH ----------------
graph = StateGraph(EmailState)
graph.add_node("email_writer", email_writer_node)
graph.add_edge(START, "email_writer")
graph.add_edge("email_writer", END)

chatbot = graph.compile(checkpointer=checkpointer)

# ---------------- NORMAL RESPONSE ----------------
def get_ai_response(user_text: str, thread_id: str = "default"):
    result = chatbot.invoke(
        {"messages": [HumanMessage(content=user_text)]},
        config={"configurable": {"thread_id": thread_id}},
    )
    return result["messages"][-1].content

# ---------------- STREAMING RESPONSE ----------------
def stream_ai_response(user_text: str, thread_id: str):
    events = chatbot.stream(
        {"messages": [HumanMessage(content=user_text)]},
        config={"configurable": {"thread_id": thread_id}},
        stream_mode="messages",
    )
    for event in events:
        if event[0].content:
            yield event[0].content
