from fastapi import FastAPI, Form
# Helps to import API and form data

from fastapi.responses import HTMLResponse
# Helps to return HTML responses

from datetime import datetime
# Helps to work with date and time

import random
# Helps to generate random numbers

from jinja2 import Template
# Helps to work with templates

from jinja2 import Environment, FileSystemLoader
# Helps to load templates from the file system

app = FastAPI()
# Create a FastAPI instance

env = Environment(loader=FileSystemLoader('templates'))

sentences = [
    "The quick brown fox jumps over the lazy dog.",
    "A journey of a thousand miles begins with a single step.",
    "To be or not to be, that is the question.",
    "All that glitters is not gold.",
    "I think, therefore I am."
]

@app.get("/", response_class=HTMLResponse)
def home():
    random_text = random.choice(sentences)
    # Select a random sentence
    start_time = datetime.now().timestamp()
    # Record the start time
    Template = env.get_template('index.html')
    # Load the template
    return Template.render(random_text=random_text,
                           start_time=start_time,
                           results=None)
    # Render helps to return the HTML with variables
    # Results is None initially because no form has been submitted yet and no data processed
    
@app.post("/result", response_class=HTMLResponse)
def result(typed_text:str =Form(...),
           start_time:float =Form(...),
           random_text:str =Form(...)):
    end_time =datetime.now().timestamp()
    #datetime.now()->gives current date and time
    #timestamp()->converts date and time to float value in seconds
    time_taken = end_time - start_time
    # Calculate time taken to type the text
    typed_words =len(typed_text.split())
    original_words = random_text.split()
    
    correct_words =sum(1 for t,o in zip(typed_text.split(), original_words) if t==o)
    # Calculate number of correct words typed for 1 in each correct word typed
    # add 1 for every correct word matched in typed and original words
    
    accuracy = round((correct_words /len(original_words))*100,2)
    # Calculate accuracy as a percentage and round to 2 decimal places
    # example: if 8 out of 10 words are correct, accuracy = (8/10)*100 = 80.00%
    
    wpm = round((typed_words /time_taken)*60)
    # Calculate words per minute (WPM) and round to nearest integer
    # time_taken is in seconds, so multiply by 60 to convert to minutes
    
    results ={
        "time_taken": round(time_taken,2),
        "typed_text": typed_text,
        "correct_words": correct_words,
        "accuracy": accuracy,
        "wpm": wpm ,
        "random_text": random_text
    }
    # Create a results dictionary to hold the calculated metrics
    # Round time_taken to 2 decimal places for better readability
    
    
    Template = env.get_template('result.html')
    # Load the template again to render results
    # means after form submission
    
    return Template.render(random_text=random_text,
                           start_time=start_time,
                           results=results)
    # Render the template with results after form submission
    # Pass the random_text and start_time again to retain context
    # results now contains the calculated metrics to be displayed
    # Render helps to return the HTML with variables
    




# python -m uvicorn main:app --reload 
