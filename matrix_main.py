"""
This program uses matrix_functions and provides a user-friendly interface.
With this interface, you can solve a generated or manually entered matrix.
ATTENTION: When executing in PyCharm, please use "Run Current File".
Otherwise, only the matrix_function doctests will be run.
"""

__author__ = "8145354, Drozdik"

import matrix_functions as m


def rand_matrix():
    """
    This function is used for generating and solving a random matrix.
    """
    print("You chose to generate random matrix!")
    n = int(input("Please enter the size of the matrix: "))
    assert n > 0
    matrix = m.create_matrix(n)
    print("Matrix was created: ")
    m.print_matrix(matrix, n)
    print("Do you wish to find..")
    while True:
        b = input("[G] The greedy path\n"
                  "[O] The optimal path\n"
                  "[E] Return\n")
        match b.upper():
            case "G":
                greedy = m.solve_greedy(matrix, n)
                print("The greedy path has a total value of ", greedy[0])
                print("And follows the path ", greedy[1])
            case "O":
                m.result = [(float('inf'), [])]
                result = m.solve_smart(matrix, n)
                print("The optimal path has a total value of ", result[0][0])
                print("And follows the path ", result[0][1])
            case 'E':
                return


def own_matrix():
    """
    This function is used to manually enter a matrix, which is then solved.
    """
    print("You chose to enter own matrix!")
    n = int(input("Please enter the size of the matrix: "))
    assert n > 0
    matrix = []
    for i in range(0, n):
        row = []
        matrix.append(row)
        for j in range(0, n):
            number = int(input(f"Please enter {j+1}. number of {i+1}. row: "))
            row.append(number)
    print("Your matrix: ")
    m.print_matrix(matrix, n)
    print("Do you wish to find..")
    while True:
        b = input("[G] The greedy path\n"
                  "[O] The optimal path\n"
                  "[E] Return\n")
        match b.upper():
            case "G":
                greedy = m.solve_greedy(matrix, n)
                print("The greedy path has a total value of ", greedy[0])
                print("And follows the path ", greedy[1])
            case "O":
                m.result = [(float('inf'), [])]
                result = m.solve_smart(matrix, n)
                print("The optimal path has a total value of ", result[0][0])
                print("And follows the path ", result[0][1])
            case 'E':
                return


def main():
    print("\n========== PATH-FINDER ==========")
    print("Welcome! Do you wish to..")
    while True:
        a = input("[1] Generate random matrix\n"
                  "[2] Enter own matrix\n"
                  "[E] Exit\n")
        match a.upper():
            case "1":
                rand_matrix()
            case "2":
                own_matrix()
            case 'E':
                break


if __name__ == "__main__":
    main()
