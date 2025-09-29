from fastapi import FastAPI,Query

app = FastAPI()
@app.get('/')

def read_root():
    return {"Message":"Hello,World"}


@app.get("/add")
def add_numbers(num1: int = Query(...,description="First number"),num2:int = Query(...,description="Second number")):
    return {"sum":num1 + num2}

@app.get("/reverse")
def reverse_string(value:str = Query(...,description="String to be reversed")):
    return {"reversed":value[::-1]}