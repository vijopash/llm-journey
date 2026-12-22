from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, ToolMessage
from langchain_ollama import ChatOllama

@tool
def calculator(operation: str, a: float, b: float) -> float:
    """Perform add, subtract, multiply or divide on two numbers."""
    return {"add": a + b, "subtract": a - b, "multiply": a * b,
            "divide": a / b if b else float("nan")}[operation]

@tool
def lookup_order(order_id: str) -> str:
    """Look up an order's status by order ID."""
    return {"1002": "shipped"}.get(order_id, "not found")

tools = [calculator, lookup_order]
by_name = {t.name: t for t in tools}
llm = ChatOllama(model="llama3.1:8b", temperature=0).bind_tools(tools)

messages = [HumanMessage("What is 12 times 9, and where is order 1002?")]
ai = llm.invoke(messages)
print(ai.tool_calls)                       # model's requested calls

messages.append(ai)
for tc in ai.tool_calls:                   # you execute them
    result = by_name[tc["name"]].invoke(tc["args"])
    messages.append(ToolMessage(content=str(result), tool_call_id=tc["id"]))

print(llm.invoke(messages).content)        # final answer