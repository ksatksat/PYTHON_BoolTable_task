#A = True
#B = True
#C = True
#X = True
#Y = True
#Z = True
## Выражение 1
#F = A and (B or not B and not C)
#print('Выражение 1: F = ' + str(F))#True
## Выражение 2
#F = not A and B or not(A or B) or B
#print('Выражение 2: F = ' + str(F))#True
## Выражение 3
#F = X or Y and not Z
#print('Выражение 3: F = ' + str(F))#True

# Import itertools to generate all possible combinations of truth values
import itertools

# Define variables (True or False)
variables = ['A', 'B', 'C', 'X', 'Y', 'Z']

# Generate all possible combinations of truth values for 6 variables
combinations = list(itertools.product([True, False], repeat=6))

# Print the table header
print(f"{'A':^5} {'B':^5} {'C':^5} {'X':^5} {'Y':^5} {'Z':^5} | {'Expr1':^10} {'Expr2':^10} {'Expr3':^10}")

# Evaluate each combination for the given logical expressions
for values in combinations:
    A, B, C, X, Y, Z = values

    # Expression 1: F = A and (B or not B and not C)
    expr1 = A and (B or (not B and not C))

    # Expression 2: F = not A and B or not (A or B) or B
    expr2 = (not A and B) or (not (A or B)) or B

    # Expression 3: F = X or Y and not Z
    expr3 = X or (Y and not Z)

    # Print the results for each combination
    print(f"{str(A):^5} {str(B):^5} {str(C):^5} {str(X):^5} {str(Y):^5} {str(Z):^5} | {str(expr1):^10} {str(expr2):^10} {str(expr3):^10}")
