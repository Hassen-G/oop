from colorama import init
from termcolor import colored, cprint

init()  # Important on Windows!

# Examples
print(colored("Hello, Alice!", "red"))
cprint("Hello, Bob!", "green")
