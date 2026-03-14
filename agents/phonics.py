from agents.llm import ask

def phonics_lesson(child):

    prompt = f'''
Create a fun phonics lesson for a 6 year old named {child}.

Teach one letter sound.
Give three words.
Ask a simple question.
'''

    return ask(prompt)