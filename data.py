from icecream import ic
import numpy as np

# There is still the issue of how the strings will look if the operation 
# is a number plus a negative(v.g. 8+-3?) 
# Seems confusing for the model (or --?)
# Answer when printing scan for +- and -- then modify accordingly 

# If this works maybe the operations could be the operations on a 
# non commutative group, just * . I wonder of it will reproduce the 
# whole group table from examples that do not neccesarily cover all 
# the table

def operate(operator, first, second):
    if operator not in ['+','-','*']:
        raise TypeError("Must be a valid operator")

    if operator=='+':
        result = first+second
    if operator=='*':
        result = first*second
    if operator =='-':
        result = first-second
    string_result = str(first)+operator+str(second)+'='+str(result)
    
    return result, string_result


def build_problem_string(problem_numbers, target, str_op_list):

    # There has to be a more elegant way of doing this, maybe an f string 
    # or build the string after each calculation
    # Example:
    # Nums: 4, 6, 2 | Target: 26 <think> 4*6=24, 24+2=26 </think> <answer> (4*6)+2 </answer> <eos>
    number_string = ', '.join([str(i) for i in problem_numbers])
    str_op = ', '.join(str_op_list)

    print('Nums: '+ number_string + 
          " | Target: "+ str(target) + 
          " <think> " + str_op + " </think> "+
          "<answer> " + "" + " </answer> <eos>")
    return


def generate_puzzle(integers):
    puzzle_numbers = rng.choice(integers, size=3, replace=False)
    ic(puzzle_numbers)

    str_op_list = []
    partial_result = rng.choice(puzzle_numbers)

    # Generate 2 thinking steps. Maybe generalize later to more steps?
    for think_step in range(2):
        # Choose an operation
        operator = rng.choice(operations)

        # Choose the second element of the binary operation
        second_element = rng.choice(puzzle_numbers)

        # Now build the operation. 
        # Careful here since + and * are commutative but - is not 
        operation_result, string_form = operate(operator, partial_result, 
                                                second_element)

        print(operation_result, string_form)
        partial_result = operation_result
        str_op_list.append(string_form)

    build_problem_string(puzzle_numbers, partial_result, str_op_list)
    print()
    return


#--------------------------------------------------------------------
n_problems = 4

integer_limit = 13
integers = np.array( [i for i in range(1, integer_limit)])
operations = ['+', '-', '*']

ic(integers)
ic(operations)

print() 


rng = np.random.default_rng()

# Example:
# Nums: 4, 6, 2 | Target: 26 <think> 4*6=24, 24+2=26 </think> <answer> (4*6)+2 </answer> <eos>

for i in range(n_problems):
    generate_puzzle(integers)
