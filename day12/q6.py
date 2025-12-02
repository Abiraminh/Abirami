from groq import Groq

client = Groq(api_key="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")
puzzle = "A bat and a ball together cost $1.10. The bat costs $1.00 more than the ball. How much does the ball cost?"
prompt = """f'
Solve the following puzzle step-by-step using the "Thought", "Action", "Result" format:
{puzzle}

Thought:
Action:
Result:
'"""
response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role": "system", "content": prompt},
        {"role":"user","content":puzzle}
    ]
)
print("Model's Response:")
print(response.choices[0].message.content)
