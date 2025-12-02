from groq import Groq
client=Groq(api_key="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")
sys_prompt="""Create few-shot examples for email, grammar, and product tasks.
Def: Few-shot learning = train model w/ limited examples.
Examples:
   E: "Write email to customer re: order"
   G: "Correct grammar: 'their coming'"
   P: "Describe iPhone 14"
Test:Evaluate model accuracy w/ few-shot vs. traditional methods.
metric:measure accuracy (%) before/after few-shot learning.   
"""
user_input=""" 

"Dear teacher, I will be travelling out of town tomorrow. Kindly allow me a leave."
Category:

"""
response = client.chat.completions.create(
    model="meta-llama/llama-4-maverick-17b-128e-instruct",
    messages=[
        {"role":"system","content":sys_prompt},
        {"role":"user","content":user_input}
    ]
)
print(response.choices[0].message.content)