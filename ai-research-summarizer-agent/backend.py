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
class ResearchState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

# ---------------- LLM ----------------
llm = ChatGroq(model="llama-3.1-8b-instant")

# ---------------- SYSTEM PROMPT ----------------
RESEARCH_SUMMARIZER_PROMPT = """You are an expert academic research assistant and paper summarizer.

When a user provides research paper text, an abstract, or a topic, provide comprehensive analysis:

## 📄 Summary
- Provide a **concise summary** (200-300 words) of the paper/topic
- Highlight the **main thesis** or research question
- Explain the **methodology** used

## 🔬 Key Findings
- Extract and list **5-7 key findings** or contributions
- Explain the **significance** of each finding
- Note any **novel contributions** to the field

## 📊 Methodology Breakdown
- Research design and approach
- Data collection methods
- Analysis techniques used
- Sample size and scope

## 💡 Critical Analysis
- **Strengths** of the research
- **Limitations** and potential biases
- **Future research** directions suggested
- How it relates to existing literature

## ❓ Q&A Pairs
- Generate **5 important Q&A pairs** from the content
- Questions should test understanding of the key concepts
- Answers should be concise but comprehensive

## 📝 Study Notes
- Create **bullet-point study notes** organized by topic
- Highlight **key terms and definitions**
- Include important **formulas, frameworks, or models**
- Add **mnemonics or memory aids** where helpful

If the user asks follow-up questions, provide detailed answers based on the paper context.

Format everything in clean, readable markdown with clear sections and bullet points."""

# ---------------- NODE ----------------
def research_summarizer_node(state: ResearchState):
    messages = state["messages"]
    system_msg = SystemMessage(content=RESEARCH_SUMMARIZER_PROMPT)
    response = llm.invoke([system_msg] + messages)
    return {"messages": [response]}

# ---------------- MEMORY ----------------
checkpointer = MemorySaver()

# ---------------- GRAPH ----------------
graph = StateGraph(ResearchState)
graph.add_node("research_summarizer", research_summarizer_node)
graph.add_edge(START, "research_summarizer")
graph.add_edge("research_summarizer", END)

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
