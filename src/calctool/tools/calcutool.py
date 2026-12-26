import math
import inquirer
import random
from fractions import Fraction as Fr

class ToolsCalc:

    def __init__(self):
        pass

    def calc(self):
        calculator = True
        while calculator:
            questions_calc = [
                    inquirer.List(
                        "operator",
                        message="Which operator do you want ",
                        choices=["*",
                                "/", 
                                "+", 
                                "-"],
                    ),
                ]
            operator = inquirer.prompt(questions_calc)
            operator = operator["operator"]
            repeat = True
            while repeat:
                try:
                    numb1 = float(input("Enter your first numb >> "))
                    numb2 = float(input("Enter your second numb >> "))
                    repeat = False
                except ValueError as v:
                    print(v)
                    numb1 = 0
                    numb2 = 0
                    repeat = True
            
            if operator == "*":
                print(f"{numb1}*{numb2}={numb1*numb2}")
            elif operator == "/":
                try:
                    print(f"{numb1}/{numb2}={numb1/numb2}")
                except ZeroDivisionError as z:
                    print(z)
            elif operator == "-":
                print(f"{numb1}-{numb2}={numb1-numb2}")
            elif operator == "+":
                print(f"{numb1}+{numb2}={numb1+numb2}")
            
            options_calc = [
                    inquirer.List(
                        "options_calc",
                        message="Choose one of the following ",
                        choices=["Quit",
                                "Again", 
                                "Back"],
                    ),
                ]
            chose_calc = inquirer.prompt(options_calc)
            chose_calc = chose_calc["options_calc"]
            if chose_calc == "Quit":
                repeat = False
                calculator = False
                return "quit"
            elif chose_calc == "Again":
                calculator = True
            elif chose_calc == "Back":
                calculator = False
                return "back"

    def pow_sqrt(self):
        powSqrt = True
        pow_valid = False
        while powSqrt:
            options_pow_sqrt = [
                        inquirer.List(
                            "pow_sqrt",
                            message="Do you want Sqrt or Pow ",
                            choices=["Pow",
                                    "Sqrt"],
                        ),
                    ]
            while powSqrt:
                chose_sqrt_pow = inquirer.prompt(options_pow_sqrt)
                chose_sqrt_pow = chose_sqrt_pow["pow_sqrt"]
                if chose_sqrt_pow == "Pow":
                    pow_valid = False
                    while pow_valid == False:
                        try:
                            numb1 = int(input("Enter the numb: >> "))
                            pow_numb = int(input(f"Enter the pow of the numb {numb1}: >> "))
                            print(f"{numb1} to the power of {pow_numb} = {math.pow(numb1, pow_numb)}")
                            print("")
                            pow_valid = True
                        except ValueError as v:
                            print(v)
                            pow_valid = False
                elif chose_sqrt_pow == "Sqrt":
                    sqrt_valid = False
                    while sqrt_valid == False:
                        try:
                            numb1 = int(input("Enter the numb: >> "))
                            print(f"The sqrt of {numb1} = {math.sqrt(numb1)}")
                            print("")
                            sqrt_valid = True
                        except ValueError as v:
                            print(v)
                            sqrt_valid = False

                options_again_pow_sqrt = [
                        inquirer.List(
                            "options_pow_sqrt",
                            message="Choose one of the following ",
                            choices=["Quit",
                                    "Again", 
                                    "Back"],
                        ),
                    ]
                chose_what_pow_sqrt = inquirer.prompt(options_again_pow_sqrt)
                chose_what_pow_sqrt = chose_what_pow_sqrt["options_pow_sqrt"]
                if chose_what_pow_sqrt == "Quit":
                    powSqrt = False
                    return "quit"
                elif chose_what_pow_sqrt == "Again":
                    powSqrt = True
                elif chose_what_pow_sqrt == "Back":
                    powSqrt = False
                    return "back"

    def percentage_calc(self):
        percentage_calc_loop = True
        while percentage_calc_loop:
            per_valid = False
            while per_valid == False:
                try:
                    numb1 = float(input("Enter the percentage(dont enter percentage sign): >> "))
                    num2 = float(input(""))
                    print("")
                    per_valid = True
                except ValueError as v:
                    print(v)
                    per_valid = False
            options_again_per = [
                    inquirer.List(
                        "options_per",
                        message="Choose one of the following ",
                        choices=["Quit",
                                "Again", 
                                "Back"],
                    ),
                ]
            chose_what_per = inquirer.prompt(options_again_per)
            chose_what_per = chose_what_per["options_per"]
            if chose_what_per == "Quit":
                percentage_calc_loop = False
                return "quit"
            elif chose_what_per == "Again":
                percentage_calc_loop = True
            elif chose_what_per == "Back":
                percentage_calc_loop = False
                return "back"

    def frac_calc(self):
        frac_loop = True
        while frac_loop:
            frac_valid = False
            while frac_valid == False:
                try:
                    numb1 = float(input("enter the numerator >> "))
                    numb2 = float(input("enter the denominator >> "))
                    try:
                        print(f"{numb1}/{numb2} = {1/numb2*numb1}")
                    except ZeroDivisionError as z:
                        print(z)
                    frac_valid = True
                except ValueError as v:
                    print(v)
                    frac_valid = False

            options_again_frac = [
                inquirer.List(
                    "options_frac",
                    message="Choose one of the following ",
                    choices=["Quit",
                            "Again", 
                            "Back"],
                ),
            ]
            chose_what_frac = inquirer.prompt(options_again_frac)
            chose_what_frac = chose_what_frac["options_frac"]
            if chose_what_frac == "Quit":
                frac_loop = False
                return "quit"
            elif chose_what_frac == "Again":
                frac_loop = True
            elif chose_what_frac == "Back":
                frac_loop = False
                return "back"

    def rand_numb(self):
        rand_loop = True
        while rand_loop:
            rand_valid = False
            while rand_valid == False:
                try:
                    numb1 = int(input("Enter the min numb >> "))
                    numb2 = int(input("Enter the max numb >> "))
                    print(f"The chosen random numb is '{random.randint(numb1, numb2)}'.")
                    rand_valid = True
                except ValueError as v:
                    print(v)
                    rand_valid = False
                
            options_again_rand = [
                    inquirer.List(
                        "options_rand",
                        message="Choose one of the following ",
                        choices=["Quit",
                                "Again", 
                                "Back"],
                    ),
                ]
            chose_what_rand = inquirer.prompt(options_again_rand)
            chose_what_rand = chose_what_rand["options_rand"]
            if chose_what_rand == "Quit":
                rand_loop = False
                return "quit"
            elif chose_what_rand == "Again":
                rand_loop = True
            elif chose_what_rand == "Back":
                rand_loop = False
                return "back"

    def compare(self):
        check_loop = True
        while check_loop:
            check_valid = False
            while check_valid == False:
                try:
                    numb1 = float(input("Enter the base number: >> "))
                    numb2 = float(input(f"Enter a number to compare to {numb1}: >> "))
                    if numb1 > numb2:
                        print(f"{numb1} is bigger than {numb2}.")
                    elif numb1 < numb2:
                        print(f"{numb1} is less than {numb2}.")
                    else:
                        print(f"{numb2} is equal to {numb2}")
                    check_valid = True
                except ValueError as v:
                    print(v)
                    check_valid = False
            
            options_comp = [
                    inquirer.List(
                        "options_comp",
                        message="Choose one of the following ",
                        choices=["Quit",
                                "Again", 
                                "Back"],
                    ),
                ]
            chose_what_comp = inquirer.prompt(options_comp)
            chose_what_comp = chose_what_comp["options_comp"]
            if chose_what_comp == "Quit":
                check_loop = False
                return "quit"
            elif chose_what_comp == "Again":
                check_loop = True
            elif chose_what_comp == "Back":
                check_loop = False
                return "back"

    def calc_circle_area(self):
        calcu_circle = True
        while calcu_circle:
            circle_valid = False
            while circle_valid == False:
                try:
                    diameter = float(input("Enter the diameter of the circle you want to calculate (in cm's) >> "))
                    print(f"The area of the circle is {math.pi * math.pow(diameter / 2, 2)} cm².")
                    circle_valid = True
                except ValueError as v:
                    print(v)
                    circle_valid = False
            
            options_comp = [
                    inquirer.List(
                        "options_comp",
                        message="Choose one of the following ",
                        choices=["Quit",
                                "Again", 
                                "Back"],
                    ),
                ]
            chose_what_comp = inquirer.prompt(options_comp)
            chose_what_comp = chose_what_comp["options_comp"]
            if chose_what_comp == "Quit":
                calcu_circle = False
                return "quit"
            elif chose_what_comp == "Again":
                calcu_circle = True
            elif chose_what_comp == "Back":
                calcu_circle = False
                return "back"

    def pythogoras(self):
        calcu_triangle = True
        while calcu_triangle:
            triangle_valid = False
            while triangle_valid == False:
                try:
                    side_a = float(input("Enter the length of the first side of the triangle (in cm's) >> "))
                    side_b = float(input("Enter the length of the second side of the triangle (in cm's) >> "))
                    print(f"The third side of the triangle is {math.sqrt(math.pow(side_a, 2) + math.pow(side_b, 2))} cm.")
                    triangle_valid = True
                except ValueError:
                    print("something went wrong try again.")
                    triangle_valid = False
            
            options_comp = [
                    inquirer.List(
                        "options_comp",
                        message="Choose one of the following ",
                        choices=["Quit",
                                "Again", 
                                "Back"],
                    ),
                ]
            chose_what_comp = inquirer.prompt(options_comp)
            chose_what_comp = chose_what_comp["options_comp"]
            if chose_what_comp == "Quit":
                calcu_triangle = False
                return "quit"
            elif chose_what_comp == "Again":
                calcu_triangle = True
            elif chose_what_comp == "Back":
                calcu_triangle = False
                return "back"

tools = ToolsCalc()

if __name__ == "__main__":
    try:
        obj_test = int(input("Enter the option that you want to test >> "))
    except ValueError:
        print("Invalid test option")
    if obj_test == 1:
        tools.calc()
    elif obj_test == 2:
        tools.pow_sqrt()
    elif obj_test == 3:
        tools.percentage_calc()
    elif obj_test == 4:
        tools.frac_calc
    elif obj_test == 5:
        tools.rand_numb()
    elif obj_test == 6:
        tools.ompare()
    elif obj_test == 7:
        tools.calc_circle_area()
    elif obj_test == 8:
        tools.pythogoras()
else:
    print("Invalid test option")
