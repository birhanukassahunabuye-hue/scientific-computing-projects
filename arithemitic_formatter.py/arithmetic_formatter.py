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
        

        #formating
    top_line = []
    bottom_line = []
    dash_line = []
    answer_line = []
    for problem in problems:
         parts = problem.split()
         num1 = parts[0]
         operator = parts[1]
         num2 = parts[2]
         #Calculate width for this problem
         width = max(len(num1), len(num2)) + 2
          
         #Line 1 : first number
         top_line.append(num1.rjust(width))
         #Line 2 : operator plust second number
         bottom_line.append(operator + num2.rjust(width-1))
         #Line 3: Dashed line
         dash_line.append('-'*width)
         #Line 4: Answer(if show_answer is true)
         if show_answers:
               if operator == '+':
                   answer = str(int(num1) + int(num2))
               else:
                    answer = str(int(num1) - int(num2))

               answer_line.append(answer.rjust(width))
     #join all problems with 4 spaces
    final_top = '    '.join(top_line)
    final_bottom = '    '.join(bottom_line)
    final_dash = '    '.join(dash_line)

    if show_answers:
         final_answer = '    '.join(answer_line)
         return final_top + '\n' + final_bottom + '\n' + final_dash + '\n' + final_answer
    else:
         return final_top + '\n' + final_bottom + '\n' + final_dash
     


print(arithmetic_arranger(["32 + 8", "1 - 1", "9999 + 1"]))
print("\nWith answers:")
print(arithmetic_arranger(["32 + 8", "1 - 1"], show_answers=True))