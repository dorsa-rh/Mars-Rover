# Toy Robot Simulator

## Introduction

This Toy Robot Simulator is a Python-based application that simulates the movement of a robot on a square tabletop with dimensions of 5 × 5 units. At any given moment, the state of the robot can be described using three variables:

- X: The horizontal position of the robot.
- Y: The vertical position of the robot.
- F: The direction in which the robot is facing.

The origin (0,0) is located at the south-west corner of the board, with both X and Y coordinates ranging from 0 to 4.

The following illustrations demonstrate the coordinate system and the possible orientations of the robot.


<p align="center">
  <img src="images/tabletop.jpeg" width="450">
  <br>
  <em>Figure 1 — Tabletop and robot representation.</em>
</p>

```text
        0     1     2     3     4
     +-----+-----+-----+-----+-----+
   4 |     |     |     |     |     |
     +-----+-----+-----+-----+-----+
   3 |     |     |     | [↑] |     |
     +-----+-----+-----+-----+-----+
   2 |     |     |     |     |     |
     +-----+-----+-----+-----+-----+
   1 |     |     |     |     |     |
     +-----+-----+-----+-----+-----+
   0 |     |     |     |     |     |
     +-----+-----+-----+-----+-----+
```
## Available Commands

The operator can interact with the robot using the following five commands.

| Command | Description |
|---|---|
| `PLACE X,Y,F` | Places the robot at a specified position on the board with a specified facing direction. |
| `MOVE` | Moves the robot one unit forward in its current facing direction. |
| `LEFT` | Rotates the robot 90° counterclockwise without changing its position. |
| `RIGHT` | Rotates the robot 90° clockwise without changing its position. |
| `REPORT` | Displays the current position and orientation of the robot. |

## Rules and Constraints

The simulation is governed by two main rules:

1. **Initial placement requirement:** The first successfully executed command must be a valid `PLACE` command. All other commands are ignored until the robot has been successfully placed on the board.

2. **Boundary constraint:** The robot must never fall off the board. Any `PLACE` or `MOVE` command that would result in the robot being positioned outside the boundaries of the board must be ignored. The robot retains its previous state and continues to accept subsequent commands.

The tabletop contains no obstacles, allowing the robot to move freely within its boundaries.

## The Algorithm

### 1. Initialisation and State Representation

To determine whether the simulation has successfully started, two approaches can be considered:

- Using a Boolean flag to indicate whether a valid `PLACE` command has been executed.
- Using the existence of a valid robot state to determine whether the robot has been placed.

The latter approach is used in this implementation to avoid introducing an additional variable.

Initially, the state of the robot is defined as:

```python
current_state = None
```

Once a valid `PLACE` command has been executed, the state is represented by a tuple containing the position and orientation of the robot:

```python
current_state = (x, y, f)
```

As long as `current_state` remains `None`, all commands other than `PLACE` are ignored.

Once the state contains a valid position and orientation, the robot can begin responding to the remaining commands.

### 2. Sequential Command Processing

The application processes commands sequentially as they are received through standard input.

Rather than storing all commands in a list and iterating through them afterwards, each command is processed individually.

This approach allows the operator to enter commands continuously without specifying the total number of commands beforehand.

Each command is also converted to uppercase, allowing the application to accept both uppercase and lowercase inputs.

```python
for command in sys.stdin:
    command = command.strip().upper()
```

### 3. Position Validation

Since the tabletop has dimensions of 5 × 5 units and the coordinate system starts at zero, a valid position must satisfy both of the following conditions:

```text
0 ≤ X ≤ 4
0 ≤ Y ≤ 4
```

A dedicated position validation function is used for both the `PLACE` and `MOVE` commands.

```python
def is_valid_position(x, y):
    return 0 <= x <= 4 and 0 <= y <= 4
```

By using a common validation function, the boundary constraint is consistently enforced throughout the simulation.

### 4. Placement Logic

The `PLACE` command is evaluated before all other commands, as it must be available regardless of whether the robot has already been placed.

The application extracts the coordinates and facing direction from the command and validates them before updating the current state. If the placement is invalid, the command is ignored and the previous state remains unchanged.

### 5. Movement Logic

The displacement of the robot depends on its current facing direction.

| Facing direction | Horizontal displacement | Vertical displacement |
|---|---:|---:|
| NORTH | 0 | +1 |
| EAST | +1 | 0 |
| SOUTH | 0 | -1 |
| WEST | -1 | 0 |

When a `MOVE` command is received, a proposed new position is calculated without immediately modifying the current state. The proposed position is then passed to the position validation function. If the new position is valid, the current state is updated. Otherwise, the original state is retained.

### 6. Rotation Logic

The four possible facing directions are stored in a list in clockwise order.

```python
directions = ["NORTH", "EAST", "SOUTH", "WEST"]
```

Rather than storing the facing direction as a string within the robot's state, its corresponding numerical index is stored.

| Index | Facing direction |
|---:|---|
| 0 | NORTH |
| 1 | EAST |
| 2 | SOUTH |
| 3 | WEST |

A clockwise rotation increases the index by one, while a counterclockwise rotation decreases it by one, indicating a right or left rotation. Additionally, modulo is used to ensure that the index remains within the range of 0 to 3.

```python
# LEFT — Counterclockwise rotation
f_new = (f - 1) % 4

# RIGHT — Clockwise rotation
f_new = (f + 1) % 4
```

### 7. Reporting

The `REPORT` command retrieves the current state of the robot and converts the numerical facing index back to its corresponding direction.

The result is displayed in the following format:

```text
X,Y,F
```

For example:

```text
3,3,NORTH
```
### 8. Algorithm Pseudocode

The following pseudocode summarises the overall execution flow of the simulator, combining the state representation, command processing and validation mechanisms described above.

```text
INITIALISE current_state = None
INITIALISE directions = [NORTH, EAST, SOUTH, WEST]

DISPLAY empty board

FOR each incoming command:

    Remove surrounding whitespace
    Convert command to uppercase

    IF command is PLACE:

        Extract X, Y and F

        IF arguments are malformed:
            CONTINUE to next command

        IF position is valid:
            Update current_state

    ELSE IF current_state is None:
        CONTINUE to next command

    ELSE IF command is MOVE:

        Calculate proposed position based on facing direction

        IF proposed position is valid:
            Update current_state

    ELSE IF command is LEFT:

        Update F = (F - 1) MOD 4

    ELSE IF command is RIGHT:

        Update F = (F + 1) MOD 4

    ELSE IF command is REPORT:

        Display X, Y and facing direction

    ELSE:

        CONTINUE to next command

    DISPLAY board using current_state

END FOR
```

The fundamental principle of this algorithm is to validate a proposed state before updating the current state, ensuring that the robot always remains within the boundaries of the tabletop.

## Additional Features and Robustness

Beyond the original problem specification, several features have been incorporated to improve the usability and robustness of the application.

### Input Handling

- **Input normalisation:** Commands and facing directions are case-insensitive, and surrounding whitespace is removed.
- **Exception handling:** Malformed placement commands, non-integer coordinates and unsupported facing directions are handled without terminating the application.
- **Command validation:** Unrecognised commands are silently ignored, allowing the simulation to continue without affecting the current state.

### Board Visualisation

A terminal-based visualisation has been implemented to provide a graphical representation of the robot's state on the tabletop without requiring external libraries.

The robot's body is represented by square brackets, with an arrow indicating its current facing direction.

| Direction | Representation |
|---|:---:|
| NORTH | [↑] |
| EAST | [→] |
| SOUTH | [↓] |
| WEST | [←] |

The board is generated directly from `current_state` rather than being stored as a separate matrix. This avoids maintaining redundant variables and keeps the visualisation independent of the simulation logic.

#### Customising the Visualisation

The frequency of board visualisation can be modified without changing the underlying simulation logic:

- **Continuous visualisation (default):** The board is displayed at initialisation and after each command that reaches the end of the simulation loop.
- **REPORT-only visualisation:** Move the `print_board(current_state)` function call inside the `REPORT` condition and remove the initial call.
- **No visualisation:** Remove or comment out both `print_board(current_state)` function calls.

This flexibility allows the application to operate either as a visual simulator or as a purely command-driven application that produces only the requested `REPORT` outputs.
## Testing and Validation

Six test cases are used to evaluate the functionality of the simulator. The first three are taken from the original problem specification, while the remaining three are designed to examine boundary constraints, invalid initial placement and recovery after rejected movements.

| Test | Expected output | Purpose |
|---|---|---|
| 1 | `0,1,NORTH` | Provided example — basic movement. |
| 2 | `0,0,WEST` | Provided example — basic rotation. |
| 3 | `3,3,NORTH` | Provided example — combined movement and rotation. |
| 4 | `1,1,NORTH` | Verifies that an invalid initial placement and subsequent commands are ignored until a valid placement is received. |
| 5 | `4,4,NORTH` | Examines boundary protection along the eastern and northern edges of the board. |
| 6 | `0,1,NORTH` | Examines boundary protection along the southern and western edges, while verifying that valid movements remain possible after rejected commands. |

### Automated Testing

The test sequences are stored in `commands.txt`, with each test separated by a blank line.

The testing script executes each sequence in an independent instance of the simulator, ensuring that every test starts with an unplaced robot.

## Running the Application

The application uses Python's standard library and does not require any external dependencies.

To start the simulator, run:

```bash
python -X utf8 MarsRover.py
```

Commands can then be entered sequentially through the terminal.

To execute the six predefined test cases, run:

```bash
python test_robot.py
```

The testing script automatically compares the reported robot states against the expected outputs and displays a summary of the results.

The script extracts the `REPORT` outputs from the application's standard output, disregarding the board visualisation, and compares them against the predefined expected results.

A summary of the passed and failed tests is displayed upon completion.
