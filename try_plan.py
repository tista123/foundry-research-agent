from langchain_core.messages import HumanMessage
from agent.nodes import plan


question = "How are AI agents being used in healthcare?"

state = {
    "question": question,
    "messages": [HumanMessage(content=question)],
    "sub_questions": [],
    "sources": [],
    "notes": [],
    "gaps": [],
    "iteration": 0,
    "final_report": ""
}

result = plan(state)

print("\nState update:")
print(result)