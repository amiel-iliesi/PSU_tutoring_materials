# Iteration and Testing

This step will focus on the score calculation functions. These are the 
dependent steps to implementing the frame functions.

I'll get started with those calculation functions. Thankfully I have the 
scoring diagram to help guide me, as well as the helpful information in the 
background section of the PDF.

## Post-Code Thoughts

I've implemented the calculation functions. As I was implementing, I realized 
that I needed a way to get the next couple of bowl values to calculate strike 
and spare bonuses, so I wrote a new helper function: `get_next_bowls`--for that 
too.

## Next Step

These are all untested, so the next step will be writing proper tests for these 
in `tests.py`. Since there's more we have to test, this will be more involved, 
and so I'll dedicate a whole new folder to show that progress.
