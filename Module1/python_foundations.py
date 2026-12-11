# Variables and Data types
## core scalar types
model_name : str = " claude-sonnet-4-5"
temperature :float = 0.7
max_tokens : int = 1024
is_streaming :bool = True

# Check types at runtime
print(type(model_name))
print(type(temperature))

# None - absense of a value
response = None
print(response is None)

# strings 
user_input = "Explain transformers in simple terms"
system_prompt = "You are a helpful AI tutor"

# f-strings - The preferred way to assemble prompts
full_prompt = f"System:{system_prompt}\nUser:{user_input}"
print(full_prompt)

# Common String methods
print(user_input.upper())
print(user_input.split())

print(user_input.replace("simple", "plain"))
print(len(user_input))

prompt = """
You are an expert data scientist.
Answer concisely in bullet points.
"""

print(prompt.strip())


# Numbers
# Integer arithmetic

tokens_used = 450
token_limit = 1024

remaining = token_limit - tokens_used 

# Float arithmetic
cost_per_token = 0.000003
total_cost = tokens_used * cost_per_token
print(f"Cost: ${total_cost:.6f}")

# Integer division and modulo
batches = tokens_used // 100
leftover = tokens_used % 100

# Built-in math
import math
print(math.log2(512))
print(math.ceil(3.1))


# control flow
def classify_response_length(token_count: int) -> str:
    if token_count < 100:
        return "short"
    elif token_count < 500:
        return "medium"
    elif token_count < 2000:
        return "long"
    else:
        return "very long"

print(classify_response_length(80)) 
print(classify_response_length(350))
print(classify_response_length(3000))


# for loops
models = ["gpt-4o", "claude-sonnet-4-5", "gemini-1.5-pro"]

#basic iteration
for model in models:
    print(f"Checking:{model}")

# with index - use enumerate, not range(len(...))
for i,model in enumerate(models):
    print(f"{i+1}.{model}")

# Iterate over key-value pairs in a dict
tokens_limits = {"gpt-4o": 128000, "claude-sonnet-4-5": 200000}
for model, limit in tokens_limits.items():
    print(f"{model}:{limit:,} tokens")


# While loops
import time

MAX_RETRIES = 3
attempt = 0

while attempt < MAX_RETRIES:
    attempt += 1
    print(f"Attempt{attempt}")
    if attempt == 2:
        print("Success!")
        break
    time.sleep(0.1)
else:
    # Runs only if loop exhausted without break
    print("All retries failed")


# Functions
# %%

def build_prompt(system: str, user: str, temperature: float = 0.7) -> str:
    """Assemble a prompt string for an LLM API call.
    
    Args:
        System: The system instruction.
        user: The user message.
        temperature: Sampling temperature (0.0 - 2.0).

    Returns:
        Formatted prompt string
        """
    return f"[System]\n{system}\n\n[User]\n{user}"

result = build_prompt(
    system= "You are a concise AI assistant.",
    user = "What is backpropagation?",
)

print(result)

# args and **kwargs
# *args -- variable positional arguments
# %%
def log_messages(*messages:str) -> None:
    for msg in messages:
        print(f"[LOG]{msg}")

log_messages("Starting","Loading Model","Done")

# **kwargs - variable keyword arguments
# %%
def create_api_payload(model: str, **kwargs) -> dict:
    payload = {"model": model}
    payload.update(kwargs)
    return payload

payload = create_api_payload(
    "claude-sonnet-4-5",
    max_tokens = 1024,
    temperature = 0.3,
    stream = True,
)

print(payload)

#Lambda functions
# %%

responses = [
    {"model": "gpt-4o", "tokens": 540},
    {"model": "claude-sonnet-4-5","tokens": 310},
    {"model": "gemini-1.5-pro", "tokens": 820}
]

# Sort by token count ascending
sorted_responses = sorted(responses, key = lambda r:r["tokens"])
for r in sorted_responses:
    print(f"{r['model']}:{r['tokens']} tokens")


# scope and closures
# %%
API_KEY = "sk-test-xxx" # module-level(global)

def get_Client():
    base_url = "https://api.antrropic.com" # local
    return f"Client({base_url}, key={API_KEY[:6]}...)"

print(get_Client())

# Closure - a function that remembers its enclosing scope
def make_counter(start: int =0):
    count = [start] # mutable container so inner function can mutate it
    def increment():
        count[0] += 1
        return count[0]
    return increment

token_counter = make_counter()
print(token_counter()) 
print(token_counter())
print(token_counter())


# Exception Handling
# %%
import time
from typing import Optional

class APIError(Exception):
    """Raised when an AI API returns an error response."""
    def __init__(self, message: str, status_code: int):
        super().__init__(message)
        self.status_code = status_code

def call_api_with_retry(
        prompt: str,
        max_retries: int = 3,
        backoff_seconds: float = 2.0,
) -> Optional[str]:
    """Call a mock API with exponential backoff on failure"""
    for attempt in range(1, max_retries + 1):
        try:
            # Simulate API call - replace with real client call

            if attempt < 3:
                raise APIError("Rate limit execeeded", 429)
            return f"Response to:{prompt}"

        except APIError as e:
            if e.status_code == 429 and attempt < max_retries:
                wait = backoff_seconds ** attempt
                print(f"Rate limited. Retrying in {wait:.1f}s...")
                time.sleep(0.01) # shortened for demo

            else: 
                raise

        except Exception as e:
            print(f"Unexpected error:{e}")
            raise

result = call_api_with_retry("what is a neural network")
print(result)


 








# %%
