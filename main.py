from joern_lib import client,graph

import asyncio
import os ;
from clean import Cleaner
from joernhelper import JoernHelper

API_KEY = "12345-plaintext-secret"  


def insecure_eval(user_input):
    return eval(user_input)  

def divide(a, b):
    return a / b   


def append_item(item, items=[]):
    items.append(item)
    return items  

# Example 1: Syntax Error
def broken_function()
    print("Missing colon")   # <- colon missing after function definition

# Example 2: NameError
def use_undefined_var():
    print(not_defined_var)   # <- variable not defined


async def main():
    filename=input("ENTER THE FILENAME:- ")
    pathcode = os.getcwd()+f"/{filename}"
    joern.visualizeGraph(data=data)


async def main():
    filename = input("ENTER THE FILENAME:- ")
    pathcode = os.getcwd() + f"/{filename}"

    # ❌ Error Injection: Syntax mistake (missing parenthesis)
    # print("This will break"   # <- missing closing parenthesis

    # ❌ Security Issue: Hardcoded secret
    SECRET_KEY = "super-insecure-hardcoded-secret"

    # ❌ Dangerous eval
    user_code = input("Enter code to eval: ")
    eval(user_code)   # <- unsafe

    # Simulated async call (will fail if client not defined)
    connections = await client.get("http://localhost:8080")

    joern = JoernHelper(connections)
    await joern.import_source(pathcode)
    data = await joern.create_graph(method_name="main")

    # ❌ Logic Bug: Division by zero
    test = 10 / 0

    joern.visualizeGraph(data=data)

if __name__ == "__main__":
    asyncio.run(main())

async def main():
    filename=input("ENTER THE FILENAME:- ")
    pathcode = os.getcwd()+f"/{filename}"
    connections = await client.get("http://localhost:8080")
    # await importcode(connections,pathcode)
    # await create_graph(connections,method_name="main")
    joern = JoernHelper(connections)
    await joern.import_source(pathcode)
    data=await joern.create_graph(method_name="main")
    # print(data)
    joern.visualizeGraph(data=data)
    


if __name__ == "__main__":
    # Your code here
    asyncio.run(main())
