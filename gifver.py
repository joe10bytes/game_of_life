import turtle
import time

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

def draw_boundaries(rows, cols, size):
    #drawing the lines for the grid once
    line_pen = turtle.Turtle()
    line_pen.hideturtle()
    line_pen.speed(0)
    line_pen.color("#333333") 
    
    start_x = -(cols * size // 2)
    start_y = (rows * size // 2)

    # Drawing horizontal lines
    for r in range(rows + 1):
        line_pen.penup()
        line_pen.goto(start_x, start_y - (r * size))
        line_pen.pendown()
        line_pen.forward(cols * size)

    # Drawing vertical lines
    line_pen.right(90)
    for c in range(cols + 1):
        line_pen.penup()
        line_pen.goto(start_x + (c * size), start_y)
        line_pen.pendown()
        line_pen.forward(rows * size)

def draw_cells(matrix, pen, size):
    pen.clear()
    rows = len(matrix)
    cols = len(matrix[0])
    
    # Cells are green
    pen.color("green")
    
    for r in range(rows):
        for c in range(cols):
            if matrix[r][c] == 1:
                x = (c * size) - (cols * size // 2)
                y = (rows * size // 2) - (r * size)
                
                pen.penup()
                pen.goto(x, y)
                pen.pendown()
                
                pen.begin_fill()
                for _ in range(4):
                    pen.forward(size - 1)
                    pen.right(90)
                pen.end_fill()
    
    turtle.update()

def run_game(initial_matrix):
    rows = len(initial_matrix)
    cols = len(initial_matrix[0])
    matrix = [row[:] for row in initial_matrix]
    cell_size = 20
    
    screen = turtle.Screen()
    screen.clear()
    screen.title("Game of Life with Grid")
    screen.bgcolor("black")
    screen.tracer(0)

    # Drawing  the grid boundaries 
    draw_boundaries(rows, cols, cell_size)

    # Setting up the pen for live cells
    cell_pen = turtle.Turtle()
    cell_pen.hideturtle()
    cell_pen.speed(0)

    try:
        while True:
            draw_cells(matrix, cell_pen, cell_size)
            matrix = update_matrix(matrix)
            time.sleep(0.3)
    except (turtle.Terminator, KeyboardInterrupt):
        pass

def main():
    rows = int(input("Enter number of rows: "))
    cols = int(input("Enter number of columns: "))
    matrix = create_matrix(rows, cols)

    print("Enter live cells' coordinates (row col). Type 'done' to finish.")
    while True:
        inp = input()
        if inp.lower() == "done":
            break
        try:
            r, c = map(int, inp.split())
            if 0 <= r < rows and 0 <= c < cols:
                matrix[r][c] = 1
            else:
                print("Out of bounds")
        except:
            print("Invalid input")

    while True:
        run_game(matrix)
        choice = input("Repeat animation? (y/n): ").lower()
        if choice != 'y':
            break

if __name__ == "__main__":
    main()