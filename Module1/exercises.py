# Token cost Exercise

def token_cost(tokens: int, model: str) -> float:
    costs_per_1k = {
        "gpt-4o" : 0.005,
        "gpt-40-mini": 0.00015,
        "claude-3-5-sonnet": 0.003,
        "gemini-2.5-pro":0.00125
    }

    if model not in costs_per_1k:
        raise ValueError(f"Unknown model: '{model}'. Supported models: {list(costs_per_1k.keys())})")

    return (tokens / 1000) * costs_per_1k[model]

# Example usage
print(f"Cost: ${token_cost(2500,'gpt-4o'):.4f}")





# Retry Decorator

import time
import functools

def retry(max_retries: int = 3, delay: float = 1.0):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_retries + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_retries:
                        print(f"Failed after {max_retries} retries.")
                        raise
                    print(f"Attempt {attempt + 1} failed ({e}), Retrying in {delay}s...")
                    time.sleep(delay)

        return wrapper
    return decorator

# Test with a function that fails the first two times
attempt_counter = 0

@retry(max_retries=3,delay=0.5)
def unstable_api_call():
    global attempt_counter
    attempt_counter += 1
    if attempt_counter < 3:
        raise ConnectionError("Temporary network glitch")

    return "Success on attempt 3!"

print(unstable_api_call())



# Temperature Label Mapper
def temperature_label(t: float) -> str:
    if t < 0.0 or t > 1.0:
        raise ValueError(f"Temperature must be between 0.0 and 1.0, got {t}")
    if t <= 0.3:
        return "precise"
    elif t <= 0.7:
        return "balanced"
    else:
        return "creative"

# Example usage
print(temperature_label(0.2))
print(temperature_label(0.5))
print(temperature_label(0.9))


# string prasing without regex
raw_text = "128000 tokens, 0.005 USD per 1K"

#1. split into two sections by the comma
token_part, cost_part = raw_text.split(",")

#2. Split each section by whitespace and grab the first element
tokens = int(token_part.strip().split()[0])
cost_per_1k = float(cost_part.strip().split()[0])

print(f"Tokens: {tokens} (type: {type(tokens).__name__})")
print(f"Cost: {cost_per_1k} (type: {type(cost_per_1k).__name__})")




    