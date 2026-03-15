# стандартная библиотека которая коллекции эффективных в работе с памятью инструментами
# Для задач итерации циклов с коллекциями
import itertools # using System;

# Это массив [] - означает хранение множества элементов в одной переменной
# 'A', 'B', 'C', 'X', 'Y', 'Z' это элементы внутри
variables = ['A', 'B', 'C', 'X', 'Y', 'Z']

# Создает все возможные вариации True False, для 6 переменных ABCXYZ
# list() это конвертирует в список
# Каждый элемент это кортеж как в примере внизу
# [(True, True, True, True, True, True), (True, True, True, True, True, False), ...]
combinations = list(itertools.product([True, False], repeat=6))

# Вывод таблицы
# f" - это вставка переменных в строку {переменная} # $"Text {variable}"
# :^5 центральное выравнивание для 5 символов для каждой переменной ABC...
# :^10 центральное выравнивание для 10 символов для каждой EXP1 EXP2 EXP3
# | - просто разделитель
print(f"{'A':^5} {'B':^5} {'C':^5} {'X':^5} {'Y':^5} {'Z':^5} | {'Expr1':^10} {'Expr2':^10} {'Expr3':^10}")

# Берем вариацию кортежа типа (True, True, True, True, True, True)
# и помещаем его в values переменную
for values in combinations:
    # извлекаем и помещаем каждый элеметн из кортежа 
    # например True внутрь переменной A например 
    # следующий True внутрь переменной B и т.д.
    A, B, C, X, Y, Z = values

    # ¬ (Negation) - в пайтоне not - в С# !
    # & (Conjunction) - в пайтоне and - в С# &
    # V (Disjunction) - в пайтоне or - в С# |

    # Выражение 1: F = A and (B or not B and not C)
    expr1 = A and (B or (not B and not C))

    # Выражение  2: F = not A and B or not (A or B) or B
    expr2 = (not A and B) or (not (A or B)) or B

    # Выражение  3: F = X or Y and not Z
    expr3 = X or (Y and not Z)

    # Вывод результатов вычислений на экран
    print(f"{str(A):^5} {str(B):^5} {str(C):^5} {str(X):^5} {str(Y):^5} {str(Z):^5} | {str(expr1):^10} {str(expr2):^10} {str(expr3):^10}")
