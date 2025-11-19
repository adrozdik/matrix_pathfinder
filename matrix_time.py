"""
This program acts as a stopwatch for the matrix-solving functions.
"""

__author__ = "8145354, Drozdik"

import time
import matrix_functions as m


def timer(n):
    """
    This function measures the amount of time it takes to solve a matrix.
    It considers the greedy and the optimal solution
    :param n: The size of the matrix
    :return: Amount of time needed
    """
    # Create and print a random matrix
    matrix = m.create_matrix(n)
    m.print_matrix(matrix, n)

    # Timing the greedy path
    start = time.time()
    m.solve_greedy(matrix, n)
    end = time.time()
    print("Time taken to find the greedy path: ", round(end - start, 5))

    # Timing the optimal path
    start = time.time()
    print("Processing..")
    m.solve_smart(matrix, n)
    end = time.time()
    print("Time taken to find the optimal path: ", round(end - start, 5))


def main():
    print("========== STOPWATCH ==========")
    n = int(input("Please enter the size of the matrix you'd like to test: "))
    timer(n)


if __name__ == "__main__":
    main()
