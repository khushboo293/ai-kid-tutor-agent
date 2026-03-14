from agents.llm import ask

def story_lesson(child):

    prompt = f'''
Write a short fun story for a 6 year old.

The hero is a child named {child}.
Include animals and adventure.
End with one simple question.
Keep it under 6 sentences.
'''

    return ask(prompt)