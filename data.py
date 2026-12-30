import random

n_problems = 7
universe = [str(i) for i in range(1,13)]

for i in range(n_problems):
    problem_numbers = random.sample(universe,3)
    number_string = ", ".join(problem_numbers)
    print(number_string)
    
