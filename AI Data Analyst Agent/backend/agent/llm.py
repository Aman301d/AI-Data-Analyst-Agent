import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from backend.agent.tools import tools
from langchain_core.messages import ToolMessage

# Load environment variables
load_dotenv()

# Get Gemini API key
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("GOOGLE_API_KEY not found in .env file")


# Create Gemini model
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=api_key,
    temperature=0.2
)


def ask_gemini(question):
    """Send a question to Gemini and return its response."""

    response = llm.invoke(question)

    return response.content


# Connect available tools to Gemini
llm_with_tools = llm.bind_tools(tools)


def test_tool_calling(question):
    """Ask Gemini to select an appropriate tool."""

    response = llm_with_tools.invoke(question)

    print("\nGEMINI RESPONSE:")
    print(response.content)

    print("\nTOOL CALLS:")

    for tool_call in response.tool_calls:
        print("Tool name:", tool_call["name"])
        print("Arguments:", tool_call["args"])



def run_agent(question):
    """Execute Gemini tool calls and return the final answer."""

    from langchain_core.messages import HumanMessage, ToolMessage

    # Start conversation with the user's question
    messages = [HumanMessage(content=question)]

    # Allow the model to make tool calls
    response = llm_with_tools.invoke(messages)

    # Add Gemini's response to conversation history
    messages.append(response) # type: ignore

    # Execute tool calls, if requested
    for tool_call in response.tool_calls:

        selected_tool = next(
            tool for tool in tools
            if tool.name == tool_call["name"]
        )

        result = selected_tool.invoke(tool_call["args"])

        # Send the tool result back using the matching tool call ID
        messages.append(
            ToolMessage(
                content=str(result),
                tool_call_id=tool_call["id"]
            ) # type: ignore
        )

    # Ask Gemini to generate the final answer
    final_response = llm.invoke(messages)

    content = final_response.content

    if isinstance(content, list):
        return "\n".join(
            item["text"]
            for item in content
            if isinstance(item, dict) and item.get("type") == "text"
        )

    return content




if __name__ == "__main__":

    question = "What is the total profit?"

    answer = run_agent(question)

    print("\nFINAL AI ANSWER:")
    print(answer)
    