from agents.llm import ask

def math_lesson(child):

    prompt = f'''
Create a simple math problem for a 6 year old named {child}.

Use numbers between 1 and 5.
Use objects like apples or stars.
'''

    return ask(prompt)