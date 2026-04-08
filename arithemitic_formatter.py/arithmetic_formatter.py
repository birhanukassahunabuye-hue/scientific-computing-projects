def arithmetic_arranger(problems, show_answers = False):
   #checking if there are too many problems
    if len(problems) > 5:
         return 'Error: Too many problems.'
    for problem in problems:
        parts = problem.split()
        #one problem should contain two numbers and one operator
        if len(parts) != 3:
             return "Error: Invalid problem format."
        num1 = parts[0]
        operator = parts[1]
        num2 = parts[2]
        #check operator
        if operator not in ['+', '-']:
             return "Error: Operator must be '+' or '-'."
        if not num1.isdigit() or not num2.isdigit():
             return 'Error: Numbers must only contain digits.'
        if len(num1) > 4 or len(num2) > 4:
             return 'Error: Numbers cannot be more than four digits.'
    return "No errors found. Ready for formatting."
print(f'\n{arithmetic_arranger(["32 + 698", "3801 - 2", "45 + 43", "123 + 49"])}')