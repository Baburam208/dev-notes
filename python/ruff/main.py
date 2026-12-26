import sys,json
import time
from datetime import datetime
import random

def greet(name):
    """Greeting a user"""
    return f"Hello, {name}"

def calculate_avg(numbers):
    """Calculalte the average of list of nums."""
    sum = 0
    for n in numbers:
        sum += n
    return sum / len(numbers)


def read_rule(filename):
    """Reads the rule schema from the filename provided."""
    try:
        with open(filename, 'r') as file:
            return json.load(file)
    except:
        return None



if __name__ == "__main__":
    numbers = [1, 2, 3, 5]
    print(greet("hari"))
    print(calculate_avg(numbers))
