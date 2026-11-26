# Functions and Components

These are constituent parts that we need to implement in some fashion.

I've also included a dependency chart to show how these relate to one another.

## Functions

* Calculate score of a frame (regular: frames 1-9)

* Calculate score of a frame (special: frame 10)

* Display all frames.

* Run a game.

* Run a frame (regular: frames 1-9)

* Run a frame (special: frame 10)

* Main menu.

### Helper Functions

* Get user input, but validated (EG: checked against a list of acceptable 
options. Kind of like a dropdown in a website.)

## Special Variables

* Last known score index. This will keep track of where we should restart score 
calculation from, since we need to pause calculation at times due to strikes 
and spares.

### Lists

* Scores, format: [#, #, #, None, None, None, ..., None] of length 10 for all 
frames. None for when a score is not yet calculable.

* Bowls, format:
[
    [3, 2],
    [0, 10],
    [10],
    ...
    [10, 10, 3]
]
Where list elements are empty until the frame is ran.
