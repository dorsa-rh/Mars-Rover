import sys



##################### Initialisation & Helper Functions: ##########################
current_state = None
directions = ["NORTH", "EAST", "SOUTH", "WEST"]

# Robot visualisation
Robot = ["[↑]", "[→]", "[↓]", "[←]"]

# Helper functions:
# { 1. To see if the position is valid (within the 5x5 grid)                                                   }
# { 2. For the MOVE command, to calculate the new position based on the current position and facing direction  }
# { 3. Visualisation function to print the current state of the robot on the grid after each report command.   }                                                 }

# 1. Position validation
def is_valid_position(x, y):
    return 0 <= x <= 4 and 0 <= y <= 4


# 2. Movement function
def move(x, y, f):

    x_new = x
    y_new = y

    if f == 0: # NORTH
        y_new = y + 1

    elif f == 1: # EAST
        x_new = x + 1

    elif f == 2: # SOUTH
        y_new = y - 1

    elif f == 3: # WEST
        x_new = x - 1

    # Would only work if the new position is valid, otherwise return the current position
    if is_valid_position(x_new, y_new):
        return (x_new, y_new, f)

    return (x, y, f)

# 3. Visualisation:
def print_board(current_state):

    print("        0     1     2     3     4")

    horizontal_line = "     +-----+-----+-----+-----+-----+"

    print(horizontal_line)

    for y in range(4, -1, -1):

        row = f"   {y} |"

        for x in range(5):

            if current_state is not None:
                robot_x, robot_y, f = current_state

                if x == robot_x and y == robot_y:
                    row += f" {Robot[f]} |"
                else:
                    row += "     |"

            else:
                row += "     |"

        print(row)
        print(horizontal_line)

    print()


print_board(current_state)


####################### The main simulation loop: ########################
for command in sys.stdin:

    command = command.strip().upper() 

    if command.startswith("PLACE "): # The first command has to be a PLACE command, ignore all else

        try: # To get the x,y,f values
            x, y, f = command[6:].split(",") 

            x = int(x)
            y = int(y)
            f = directions.index(f.strip())

            if is_valid_position(x, y):
                current_state = (x, y, f)

        except ValueError: # For invalid values in PLACE
            continue

    elif current_state is None:
        continue

    elif command == "MOVE":
        current_state = move(*current_state)


    # For LEFT and RIGHT command: we made a list of NORTH,EAST,SOUTH,WEST (directions in clockwise order).
    # This will be used to move right(+1) or left(-1) in the list for 90 degree turns. 
    # As the list has 4 values, we use modulo 4 to wrap around the list when we reach the end or beginning.
    elif command == "LEFT":
        x, y, f = current_state
        current_state = (x, y, (f - 1) % 4)

    elif command == "RIGHT":
        x, y, f = current_state
        current_state = (x, y, (f + 1) % 4)

    elif command == "REPORT":
        x, y, f = current_state
        print(f"{x},{y},{directions[f]}")

    else:
        continue

    print_board(current_state)