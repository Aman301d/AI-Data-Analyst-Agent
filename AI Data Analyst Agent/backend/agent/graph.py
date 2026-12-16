from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_core.messages import HumanMessage,SystemMessage
from typing import TypedDict, Annotated
from langgraph.graph.message import add_messages



from backend.agent.llm import llm
from backend.agent.tools import tools as pandas_tools
from backend.agent.sql_tools import sql_tools

# 1. Define the agent state
class AgentState(TypedDict):
    messages: Annotated[list, add_messages]


# 2. Connect Gemini to our tools
# Combine Pandas and SQL tools
all_tools = pandas_tools + sql_tools

# Give Gemini access to all tools
llm_with_tools = llm.bind_tools(all_tools)


# 3. Create the agent node
def agent_node(state: AgentState):

    system_message = SystemMessage(
        content="""
        You are NEXUS AI, an intelligent data analyst.

        Your job is to analyse the currently active dataset
        using the available Pandas and SQL tools.

        IMPORTANT INSTRUCTIONS:

        1. Never assume the dataset is a sales dataset.

        2. First inspect the dataset using the overview tools
           when you do not know its structure.

        3. Always use the actual column names available
           in the dataset.

        4. Use Pandas or SQL tools whenever calculations
           or data retrieval are required.

        5. Never invent statistics, numbers or results.

        6. Explain your findings in simple, clear language.

        7. When comparing categories, mention the relevant
           values and identify the highest or lowest where
           appropriate.

        8. If a requested column does not exist, explain
           that clearly to the user.

        You are an intelligent data analyst, not just
        a sales report generator.
        """
    )

    messages = [system_message] + state["messages"]

    response = llm_with_tools.invoke(messages)

    return {"messages": [response]}


# 4. Create the tool execution node
tool_node = ToolNode(all_tools)


# 5. Build the graph
builder = StateGraph(AgentState)

builder.add_node("agent", agent_node)
builder.add_node("tools", tool_node)

builder.add_edge(START, "agent")

builder.add_conditional_edges(
    "agent",
    tools_condition
)

builder.add_edge("tools", "agent")


# 6. Compile the graph
agent_graph = builder.compile()


# 7. Test the agent
if __name__ == "__main__":

    question = "Which region generated the highest sales? Use the SQL analysis tools."

    result = agent_graph.invoke({
        "messages": [
            HumanMessage(content=question)
        ]
    })

    
    print("\nFINAL AI ANSWER:")

    answer = result["messages"][-1].content

    if isinstance(answer, list):
        for item in answer:
            if isinstance(item, dict) and item.get("type") == "text":
                print(item["text"])
    else:
        print(answer)
