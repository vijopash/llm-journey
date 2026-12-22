import json
import ollama

MODEL = "llama3.1:8b"

# ---- The actual functions (your code) ----
def calculator(operation: str, a: float, b: float):
    if operation == "add": return a + b
    if operation == "subtract": return a - b
    if operation == "multiply": return a * b
    if operation == "divide":
        return a / b if b != 0 else "Error: division by zero"
    return "Error: unknown operation"

ORDERS = {  # mock database
    "1001": {"status": "delivered", "item": "Laptop"},
    "1002": {"status": "shipped", "item": "Headphones"},
}
def lookup_order(order_id: str):
    return ORDERS.get(str(order_id), "Order not found")

def get_weather(city: str):  # mock
    return {"city": city, "temp_c": 32, "condition": "Sunny"}

AVAILABLE = {"calculator": calculator, "lookup_order": lookup_order,
             "get_weather": get_weather}

# ---- Tool definitions (what the model sees) ----
tools = [
    {"type": "function", "function": {
        "name": "calculator",
        "description": "Perform exact arithmetic on two numbers. Use this for any math.",
        "parameters": {"type": "object", "properties": {
            "operation": {"type": "string", "enum": ["add", "subtract", "multiply", "divide"]},
            "a": {"type": "number"}, "b": {"type": "number"}},
            "required": ["operation", "a", "b"]}}},
    {"type": "function", "function": {
        "name": "lookup_order",
        "description": "Look up an order's status and item by its order ID.",
        "parameters": {"type": "object", "properties": {
            "order_id": {"type": "string"}}, "required": ["order_id"]}}},
    {"type": "function", "function": {
        "name": "get_weather",
        "description": "Get the current weather for a city.",
        "parameters": {"type": "object", "properties": {
            "city": {"type": "string"}}, "required": ["city"]}}},
    {"type": "function", "function": {
            "name": "joke",
            "description": "Tell a joke about the AI.",
            "parameters": {"type": "object", "properties": {
                "topic": {"type": "string"}}, "required": ["topic"]}}},
]

def run(user_input: str, max_steps: int = 50):
    messages = [{"role": "user", "content": user_input}]
    for _ in range(max_steps):                      # safety cap on the loop
        resp = ollama.chat(model=MODEL, messages=messages, tools=tools)
        msg = resp.message

        if not msg.tool_calls:                      # model is done
            return msg.content

        messages.append(msg)                        # keep the tool request in history
        for call in msg.tool_calls:
            name, args = call.function.name, dict(call.function.arguments)
            print(f"🔧 Calling {name}({args})")
            try:
                result = AVAILABLE[name](**args)
            except Exception as e:                  # small models sometimes send bad args
                result = f"Error: {e}"
            messages.append({"role": "tool", "tool_name": name,
                             "content": json.dumps(result)})
    return "Stopped: too many tool steps."

if __name__ == "__main__":
    for q in ["What is 23 * 47?",
              "Where is order 1002?",
              "What's the weather in Surat and what is 100 / 4?",
              "Tell me a joke on the AI"]:                    # should NOT call any tool
        print(f"\n❓ {q}\n💬 {run(q)}")