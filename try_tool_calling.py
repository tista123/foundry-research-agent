from langchain_core.messages import HumanMessage
from llm import get_llm
from agent.tools import search_arxiv

llm = get_llm()

llm_with_tools = llm.bind_tools([search_arxiv])

# Step 1: User request
messages = [
    HumanMessage(
        content="Search arXiv for research papers about AI agents in healthcare."
    )
]

# Step 2: LLM decides which tool to call
response = llm_with_tools.invoke(messages)

messages.append(response)

# Step 3: Execute the requested tools
for tool_call in response.tool_calls:

    print("\nTool selected:", tool_call["name"])
    print("Arguments:", tool_call["args"])

    if tool_call["name"] == "search_arxiv":

        tool_result = search_arxiv.invoke(tool_call)

        print("\nTool result:")
        print(tool_result.content)

        messages.append(tool_result)

# Step 4: Send the retrieved information back to the LLM
final_response = llm.invoke(messages)

# Step 5: Display the final answer
print("\nFinal answer:")
print(final_response.text)