# Building a conversation history
conversation = []
conversation.append({"role":"user", "content":"Hello"})
conversation.append({"role":"assistant","content":"Hi! How can I help"})
conversation.append({"role":"user","content":"Explain RAG"})

print(len(conversation))
print(conversation[0])
print(conversation[-1])
print(conversation[1:3])

# Useful list methods
scores = [0.91, 0.76, 0.88, 0.65, 0.95]
scores.sort(reverse=True)
print(scores)

print(max(scores),min(scores))


# Remove by value vs by index
scores.remove(0.76)
popped = scores.pop()
print(popped, scores)


# Dictionaries
# Building an LLM API payload

payload = {
    "model" : "claude-sonnet-4-5",
    "max_tokens": 1024,
    "temperature": 0.7,
    "messages": [
        {"role" : "user","content": "what is attention in transformers?"}],}

# Access
print(payload["model"])
print(payload.get("top_p",1.0))

# Update
payload["temperature"] = 0.3
payload.update({"stream": True,"top_k":40})

# Iteration
for key,value in payload.items():
    if not isinstance(value, list):
        print(f"{key}:{value}")

# Membership check
print("stream" in payload)
print("top_p" in payload)







