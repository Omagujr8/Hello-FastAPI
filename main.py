from fastapi import FastAPI
from datetime import datetime
from typing import Optional
import random

app = FastAPI()


quotes = [
    "Success is for those who are doing, not for those who know how to do!",
    "Stay hungry, stay foolish.",
    "The best way to predict the future is to create it.",
    "Never stop learning.",
    "Practice makes progress not perfect."
]

@app.get("/")
def root():
    return {
        "message": "Welcome World!"
    }

@app.get("/greet/{name}")
def greet(name: str):
    return {
        "message": f"Hello, {name}! Welcome to the World."
    }

@app.get("/time")
def get_time():
    return {
        "current_date_time": datetime.now()
    }

@app.get("/quote")
def get_quote(index: Optional[int] = None):

    if index is not None:
        if 0 <= index < len(quotes):
            return {
                "quote": quotes[index]
            }
        return {
            "error": "Invalid quote index"
        }

    return {
        "quote": random.choice(quotes)
    }