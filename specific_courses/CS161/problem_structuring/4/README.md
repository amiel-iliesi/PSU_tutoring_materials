# Iteration and Testing

Now that we've implemented a few of the least dependent functions, and have a 
working menu, let's work on the level of function.

We're going to **structure** the `run_game` function. This is like how we wrote 
our menu first, we are going to give structure to the `run_game` process, and 
then implement the functions as they come up in our structuring.

I'll implement the in-code outline for the `run_game` function, and return here 
with any post-structuring thoughts, and thoughts for the next iteration.

## Post-Code Thoughts

The function definitions we wrote for `run_frame` and `run_frame_last` slotted 
into our `run_game` outline very well. Our static type-checking confirmed no 
issues with the type definitions.

We can't test our `run_game` yet because it depends on some inner functions, 
but now that we've outlined the main game, we've solidified our expectation for 
**how those inner functions will be used**. This will help us implement them 
properly.

## Next Step

We want to write the `run_frame` and `run_frame_last` soon, so that we can test 
`run_game` but if we look at our **dependencies** diagram, we can see they both 
rely on `calculate_score` and `calculate_score_last` respectively. Let's 
implement those score functions first. That will allow us to implement the 
frame functions fully, and finally test the `run_game` function.
