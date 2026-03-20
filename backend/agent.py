from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
from langgraph.graph import StateGraph

# ✅ Add your API key here
llm = ChatGroq(
    model="gemma2-9b-it",
    api_key="YOUR_API_KEY_HERE",
    temperature=0
)

# State
class State(dict):
    pass

# TOOL 1: Log Interaction (LLM + fallback)
def log_interaction(state):
    msg = state["message"]
    try:
        response = llm.invoke([HumanMessage(content=msg)])
        return {"response": response.content}
    except Exception as e:
        return {"response": f"Logged interaction: {msg}"}  # fallback

# TOOL 2
def edit_interaction(state):
    return {"response": "Interaction updated successfully"}

# TOOL 3
def get_history(state):
    return {"response": "Showing past interactions"}

# TOOL 4
def schedule_followup(state):
    return {"response": "Follow-up scheduled"}

# TOOL 5
def suggest_action(state):
    return {"response": "Suggested next best action"}

# Router
def router(state):
    msg = state["message"].lower()

    if "edit" in msg:
        return "edit"
    elif "history" in msg:
        return "history"
    elif "follow" in msg:
        return "follow"
    elif "suggest" in msg:
        return "suggest"
    else:
        return "log"

# Graph
graph = StateGraph(State)

graph.add_node("log", log_interaction)
graph.add_node("edit", edit_interaction)
graph.add_node("history", get_history)
graph.add_node("follow", schedule_followup)
graph.add_node("suggest", suggest_action)

graph.set_entry_point("log")

graph.add_conditional_edges(
    "log",
    router,
    {
        "log": "log",
        "edit": "edit",
        "history": "history",
        "follow": "follow",
        "suggest": "suggest"
    }
)

app_graph = graph.compile()