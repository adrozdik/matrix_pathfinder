"""
This file contains the functions for the matrix_main program.
The functions below are used to:
- create random matrices
- find the greedy path
- find the best path
- show the result
"""

__author__ = "8145354, Drozdik"

import random
import doctest

result = [(float('inf'), [])]


def create_matrix(n):
    """
    This function generates a random matrix of the specified size.
    :param n: The size of the matrix
    :return: Matrix with random numbers
    """
    if n < 2:  # Excludes invalid inputs
        print("Matrix is too small")  # Error message
        exit(1)  # Stops the code

    # Generating an n x n matrix with values from -9 to 9
    matrix = [[random.randint(-9, 9) for _ in range(n)] for _ in range(n)]
    return matrix  # returning the matrix


def print_matrix(matrix, n):
    """
    This function shows the matrix properly formatted.
    :param matrix: The matrix in form of lists
    :param n: The size of the matrix
    :return: Nicely printed matrix
    """
    print()  # Space for visual appeal
    for i in range(n):
        for j in range(n):
            # Centering each number vertically and horizontally
            print('{:3}'.format(matrix[i][j]), end=" ")
        print()  # New line after each list
    print()  # Space for visual appeal


def find_edge(x, y, n):
    """
    This function checks if any adjacent fields are outside the matrix.
    Those fields are then removed from the list of possible moves.
    :param x: x coordinate of current position
    :param y: y coordinate of current position
    :param n: The size of the matrix
    :return: Correct list of adjacent fields

    >>> find_edge(0, 1, 3)
    [[1, 1], [0, 0], [0, 2]]
    >>> find_edge(1, 1, 4)
    [[0, 1], [2, 1], [1, 0], [1, 2]]
    >>> find_edge(1, 0, 2)
    [[0, 0], [1, 1]]
    """
    candidates = [[x - 1, y], [x + 1, y], [x, y - 1], [x, y + 1]]
    if x == 0:
        candidates.remove([x - 1, y])
    elif x == n - 1:
        candidates.remove([x + 1, y])
    if y == 0:
        candidates.remove([x, y - 1])
    elif y == n - 1:
        candidates.remove([x, y + 1])
    return candidates


def find_candidates(turns, x, y, n):
    """
    This function finds candidates in the adjacent fields.
    A candidate is a field which has not been visited before.
    :param turns: List of fields visited before
    :param x: x coordinate of current position
    :param y: y coordinate of current position
    :param n: The size of the matrix
    :return: List of candidates for the next position
    """
    # Not considering fields beyond the matrix
    candidates = find_edge(x, y, n)

    # Looking for possible next turns
    for check in candidates[:]:  # Checking if any candidate...
        if check in turns:  # ... was visited before
            candidates.remove(check)  # Removed if it applies
    if not candidates:  # In case of a dead end
        return None
    return candidates  # List of unvisited, adjacent fields


def solve_greedy(matrix, n):
    """
    This function finds a top-left to bottom-right matrix path.
    To find the path, the greedy-algorithm is used.
    All values in the path are added to a total value.
    :param matrix: Matrix in form of a list of lists
    :param n: The size of the matrix
    :return: Total value and list of turns

    >>> solve_greedy([[6, -9], [-4, -5]], 2)
    (-8, [[0, 0], [0, 1], [1, 1]])
    >>> solve_greedy([[-9, -2, -2], [8, 9, 3], [-5, 8, -8]], 3)
    (-18, [[0, 0], [0, 1], [0, 2], [1, 2], [2, 2]])
    >>> solve_greedy([[-1, -1, 8, 3], [-6, -2, -9, 8], [4, -7, -5, -3], [4, 1, 5, 2]], 4)
    // Greedy path leads to a dead end! //
    (-21, [[0, 0], [1, 0], [1, 1], [1, 2], [2, 2], [2, 1], [3, 1], [3, 0], [2, 0]])
    """
    # Setting starting values of variables
    total = 0
    pos = [0, 0]
    turns = [[0, 0]]

    # Finding the greedy solution
    while pos != [n - 1, n - 1]:  # While not in bottom-right
        # Add the value of current position to the total value
        total += matrix[pos[0]][pos[1]]

        # Finds possible next turns
        options = find_candidates(turns, pos[0], pos[1], n)
        if options is None:  # In case of a dead end
            print("// Greedy path leads to a dead end! //")
            return total, turns

        # Setting first field in options as best for comparison
        best = options[0]

        # For each field in the options
        for temp in options:
            # If value of temp is lower than the value of best
            if matrix[temp[0]][temp[1]] < matrix[best[0]][best[1]]:
                best = temp  # Set temp as the new best

        if [n - 1, n - 1] in options:  # If goal in options
            best = [n - 1, n - 1]  # Go to goal

        # Adding the best field to the list of turns
        turns.append(best)

        # Setting the best field as the next position
        pos[0] = best[0]
        pos[1] = best[1]

    total += matrix[pos[0]][pos[1]]  # Adding goal value to total value

    return total, turns


def find_paths(matrix, pos, total, n, turns):
    """
    This function finds the best path from top-left to bottom-right.
    :param matrix: The matrix used
    :param pos: Current position (x, y)
    :param total: Total value of path
    :param n: The size of the matrix
    :param turns: List of turns made
    :return: Total value of path and list of turns made
    """
    turns.append(pos)  # Add current position to turns
    total += matrix[pos[0]][pos[1]]  # Add current value to total

    if pos == [n - 1, n - 1]:  # If goal reached
        return total, turns

    options = find_edge(pos[0], pos[1], n)  # Excluding fields beyond matrix

    # Finding the best solution
    for cell in options[:]:  # For each option
        if cell in turns:  # Check if visited before
            options.remove(cell)  # Remove if applies
            continue
        temp = find_paths(matrix, cell, total, n, list.copy(turns))

        # Shortens runtime by avoiding long lists
        if temp:
            if temp[0] < result[0][0]:  # If new path has less value
                result.pop(0)  # Remove old path
                result.append(temp)  # Add path with less value

            # If new path has equal value, choose shorter path
            elif temp[0] == result[0][0] and len(temp[1]) < len(result[0][1]):
                result.pop(0)  # Remove old path
                result.append(temp)  # Add shorter path


def solve_smart(matrix, n):
    """
    Finding the best path from the top-left to the bottom-right corners.
    :param matrix: The matrix to be solved
    :param n: The size of the matrix
    :return: Total value of the path and a list of turns made

    >>> solve_smart([[0, -7], [0, 7]], 2)
    [(0, [[0, 0], [0, 1], [1, 1]])]
    >>> solve_smart([[-8, 6, -7], [6, -6, 6], [7, 6, 5]], 3)
    [(2, [[0, 0], [0, 1], [0, 2], [1, 2], [2, 2]])]
    >>> solve_smart([[-3, 4, 7, 0], [-4, 2, 5, -4], [7, 1, 9, -6], [3, -6, -5, 3]], 4)
    [(-12, [[0, 0], [1, 0], [1, 1], [2, 1], [3, 1], [3, 2], [3, 3]])]
    """
    # Setting starting values of variables
    result.pop()
    result.append((float('inf'), []))
    total = 0
    pos = [0, 0]
    turns = []

    # Finding the optimal solution
    find_paths(matrix, pos, total, n, turns)

    return result


if __name__ == "__main__":
    doctest.testmod()
