# Testing

In the last iteration we came up with our calculating functions, and a new 
helper function. These are fully implemented and don't depend on any other 
remaining functions, so we should test them out now before we proceed.

I'll write those tests in `tests.py`, so take a look there to see how that 
ended up looking.

## Changes

Any bugs or edge-case behavior the tests caught will go here, and I will have 
applied those changes in `bowling.py`.

* `calculate_score`: bounds checking for `frame_index` added.

Everything else worked fine!

## Next Step

Now that we've tested everything up to this point we can proceed with high 
confidence in our code! We can now implement the `run_frame` and 
`run_frame_last` functions, and test them!
