# Toy Robot Simulator

## Introduction

This Toy Robot Simulator is a Python-based application that simulates the movement of a robot on a square tabletop with dimensions of 5 × 5 units. At any given moment, the state of the robot can be described using three variables:

- X: The horizontal position of the robot.
- Y: The vertical position of the robot.
- F: The direction in which the robot is facing.

The origin (0,0) is located at the south-west corner of the board, with both X and Y coordinates ranging from 0 to 4.

The following illustration demonstrates the coordinate system and the possible orientations of the robot.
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

There are four categories of commands, consisting of five individual commands that the operator can use to interact with the robot.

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

The application extracts the coordinates and facing direction from the command and validates them before updating the current state.

If the placement is invalid, the command is ignored and the previous state remains unchanged.

This also allows the operator to reposition the robot at any stage of the simulation using another valid `PLACE` command.

### 5. Movement Logic

The displacement of the robot depends on its current facing direction.

| Facing direction | Horizontal displacement | Vertical displacement |
|---|---:|---:|
| NORTH | 0 | +1 |
| EAST | +1 | 0 |
| SOUTH | 0 | -1 |
| WEST | -1 | 0 |

When a `MOVE` command is received, a proposed new position is calculated without immediately modifying the current state.

The proposed position is then passed to the position validation function.

If the new position is valid, the current state is updated. Otherwise, the original state is retained.

This ensures that the robot never occupies an invalid position, even temporarily.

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

A clockwise rotation increases the index by one, while a counterclockwise rotation decreases it by one.

Modulo arithmetic is used to ensure that the index remains within the range of 0 to 3.

```python
# LEFT — Counterclockwise rotation
f_new = (f - 1) % 4

# RIGHT — Clockwise rotation
f_new = (f + 1) % 4
```

Neither rotation modifies the X or Y coordinates of the robot.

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

Unlike the other valid commands, `REPORT` does not modify the state of the robot.


## Testing and Validation

The first three test cases are taken directly from the original problem specification and demonstrate the basic functionality of the simulator.

Additional test cases have been designed to verify the application's behaviour under boundary conditions, invalid inputs and different command sequences.

| Test | Description | Purpose |
|---|---|---|
| 1–3 | Provided examples | Verify basic movement, rotation and combined command execution. |
| 4 | Commands before placement | Ensure that commands are ignored until a valid initial placement. |
| 5 | Invalid initial placement | Ensure that an out-of-bounds placement does not initialise the simulation. |
| 6 | Boundary protection | Verify that the robot cannot fall off any of the four sides of the board. |
| 7 | Recovery after invalid movement | Ensure that valid commands can still be executed after rejected movements. |
| 8 | Valid repositioning | Verify that subsequent `PLACE` commands can update the robot's position and orientation. |
| 9 | Invalid repositioning | Ensure that an invalid placement does not overwrite an existing valid state. |
| 10 | Rotation and index wrapping | Verify that clockwise and counterclockwise rotations correctly wrap around the direction list without changing the robot's position. |
| 11 | Malformed commands | Ensure that invalid coordinates, directions and unrecognised commands do not interrupt the simulation. |
| 12 | Case-insensitive input | Verify that commands and directions are accepted regardless of capitalisation. |
| 13 | Repeated reporting | Ensure that the `REPORT` command does not modify the robot's state. |

These tests collectively cover normal operation, boundary value analysis, invalid input handling and state preservation.

Each test is performed independently, starting with an unplaced robot and with board visualisation disabled to simplify comparison between the actual and expected outputs.
