from groq import Groq
client = Groq(api_key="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")
sys_prompt="""generate a brief prompt from the long prompt given by the user.Then build a compressed version with:
short instructions,abbreviations,compact examples
"""
user=input("give the prompt:")
response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role":"system","content":sys_prompt},
        {"role": "user", "content": user}
    ]
)

print("\nExplanation:")
print(response.choices[0].message.content)
