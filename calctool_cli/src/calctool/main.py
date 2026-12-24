import pyfiglet
import colorama
import os
import inquirer
from colorama import Fore
from calctool.tools.calcutool import *

tools = ToolsCalc()

def quit_cli():
    os.system('cls' if os.name == 'nt' else 'clear')
    quit()

def main():
    os.system('cls' if os.name == 'nt' else 'clear')
    colorama.init(autoreset=True)
    app_name = "Calctool"
    print(Fore.CYAN + pyfiglet.figlet_format(app_name, font="ansi_shadow"))

    questions_menu = [
        inquirer.List(
            "what_tool",
            message="Choose a tool: (Navigate with arrow keys, enter to submit.)",
            choices=["Basic Calculator(1)",
                    "Pow and sqrt(2)", 
                    "Percentage calculator(3)", 
                    "Fraction calculator(4)", 
                    "Random numb(5)",
                    "Number compare(6)",
                    "Circle area calculator(7)",
                    "Pythagoras calculator (8)",
                    "Quit"],
        ),
    ]

    tool = inquirer.prompt(questions_menu)
    tool = tool["what_tool"]
    print(tool)
    if tool == "Quit":
        quit_cli()
    elif tool == "Basic Calculator(1)":
        os.system('cls' if os.name == 'nt' else 'clear')
        print(Fore.CYAN + pyfiglet.figlet_format("Calctool(1)", font="ansi_shadow"))
        awnser = tools.calc()
        if awnser == "back":
            main()
        else:
            quit_cli()
    elif tool == "Pow and sqrt(2)":
        os.system('cls' if os.name == 'nt' else 'clear')
        print(Fore.CYAN + pyfiglet.figlet_format("Calctool(2)", font="ansi_shadow"))
        awnser = tools.pow_sqrt()
        if awnser == "back":
            main()
        else:
            quit_cli()
    elif tool == "Percentage calculator(3)":
        os.system('cls' if os.name == 'nt' else 'clear')
        print(Fore.CYAN + pyfiglet.figlet_format("Calctool(3)", font="ansi_shadow"))
        awnser = tools.percentage_calc()
        if awnser == "back":
            main()
        else:
            quit_cli()
    elif tool == "Fraction calculator(4)":
        os.system('cls' if os.name == 'nt' else 'clear')
        print(Fore.CYAN + pyfiglet.figlet_format("Calctool(4)", font="ansi_shadow"))
        awnser = tools.frac_calc()
        if awnser == "back":
            main()
        else:
            quit_cli() 
    elif tool == "Random numb(5)":
        os.system('cls' if os.name == 'nt' else 'clear')
        print(Fore.CYAN + pyfiglet.figlet_format("Calctool(5)", font="ansi_shadow"))
        awnser = tools.rand_numb()
        if awnser == "back":
            main()
        else:
            quit_cli()
    elif tool == "Number compare(6)":
        os.system('cls' if os.name == 'nt' else 'clear')
        print(Fore.CYAN + pyfiglet.figlet_format("Calctool(6)", font="ansi_shadow"))
        awnser = tools.compare()
        if awnser == "back":
            main()
        else:
            quit_cli()
    elif tool == "Circle area calculator(7)":
        os.system('cls' if os.name == 'nt' else 'clear')
        print(Fore.CYAN + pyfiglet.figlet_format("Calctool(7)", font="ansi_shadow"))
        awnser = tools.calc_circle_area()
        if awnser == "back":
            main()
        else:
            quit_cli()
    elif tool == "Pythagoras calculator (8)":
        os.system('cls' if os.name == 'nt' else 'clear')
        print(Fore.CYAN + pyfiglet.figlet_format("Calctool(8)", font="ansi_shadow"))
        awnser = tools.pythogoras()
        if awnser == "back":
            main()
        else:
            quit_cli()


if __name__ == "__main__":
    main()
