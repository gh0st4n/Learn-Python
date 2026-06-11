# Function
from datetime import datetime

def show_date() -> None:
    print(datetime.now())

def name(name:str) -> None:
    print(f"Hello {name}")

def add(a:int, b:int) -> int:
    return a + b
    
show_date()
name("Mifathul Jannah")
print(add(10, 2))