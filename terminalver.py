import time
import csv

def create_matrix(rows, cols):
    return [[0 for _ in range(cols)] for _ in range(rows)]

def sum_of_neighbors(matrix, row, col):
    rows, cols = len(matrix), len(matrix[0])
    total = 0
    for i in [-1, 0, 1]:
        for j in [-1, 0, 1]:
            if i == 0 and j == 0:
                continue
            r = row + i
            c = (col + j) % cols  
            if 0 <= r < rows:     
                total += matrix[r][c]
    return total

def update_matrix(matrix):
    rows, cols = len(matrix), len(matrix[0])
    new_matrix = create_matrix(rows, cols)
    for r in range(rows):
        for c in range(cols):
            neighbors = sum_of_neighbors(matrix, r, c)
            if matrix[r][c] == 1:
                if neighbors in [2, 3]:
                    new_matrix[r][c] = 1
            else:
                if neighbors == 3:
                    new_matrix[r][c] = 1
    return new_matrix

def print_matrix(matrix):
    symbols = {0: "🟥", 1: "🟩"}
    for row in matrix:
        print("".join(symbols[val] for val in row))

def clear_screen():
    print("\n" * 30)

def write_blank_csv(filename, rows, cols):
    with open(filename, "w") as f:
        for _ in range(rows):
            f.write(",".join("0" for _ in range(cols)) + "\n")

def read_csv_matrix(filename):
    matrix = []
    with open(filename, "r") as f:
        reader = csv.reader(f, delimiter=",")
        for row in reader:
            matrix.append([int(x) for x in row])
    return matrix

def run_game(matrix):
    while True:
        print_matrix(matrix)
        time.sleep(1)
        clear_screen()
        matrix = update_matrix(matrix)

def main():
    rows = int(input("Enter number of rows: "))
    cols = int(input("Enter number of columns: "))
    filename = "board.csv"

    write_blank_csv(filename, rows, cols)
    matrix = read_csv_matrix(filename)

    print("Enter live cells' coordinates as 'row col'. Type 'done' to finish.")
    while True:
        inp = input()
        if inp.lower() == "done":
            break
        try:
            r, c = map(int, inp.split())
            if 0 <= r < rows and 0 <= c < cols:
                matrix[r][c] = 1
            else:
                print("Out of grid's bounds")
        except:
            print("Invalid input")

    with open(filename, "w") as f:
        for row in matrix:
            f.write(",".join(str(val) for val in row) + "\n")

    print("\nInitial grid:")
    print_matrix(matrix)
    input("\nPress Enter to start")

    run_game(matrix)

main()
