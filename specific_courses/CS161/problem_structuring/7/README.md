# Iteration and Testing

In our last iteration, we tested our calculation functions, and now we can 
implement and test our `run_frame` and `run_frame_last` functions.

Also, since we implemented our structure for the `run_game` function, this 
means that this is also ready to be tested, afterwards.

## Changes Made

* `run_frame`/`run_frame_last`: input validation for pins dropped pulled out 
into seperate helper function: `get_pins_dropped`.
* `run_game`: included `display_frames` call that was forgotten in previous 
structuring step.

## Post-Code Thoughts

Everything worked very cleanly, with just the minor edits mentioned above!

## Next Steps

In the next directory I'll just put my final thoughts, and leave the project 
directory in the state it needs to be for the submission!
