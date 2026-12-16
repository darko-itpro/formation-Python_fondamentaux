def say_hello():
    print("Hello World")
    print("to all")

print(say_hello())

def give_hello() -> str:
    value = "Hello given"
    return value

print(give_hello())

def say_hello_to(name: str):
    print("Hello", name)
    
say_hello_to("Me")


def say_hello(name: str = "World"):
    print("Hello", name)

say_hello()
say_hello("Me")


def create_account(acc_id: str, value: int = 100, overdraft:bool = False):
    print(acc_id, value, overdraft)

create_account("My id", 10_000_000, True)
create_account("My id", 10_000_000)
create_account("My id")
create_account(acc_id="My id", overdraft=True)