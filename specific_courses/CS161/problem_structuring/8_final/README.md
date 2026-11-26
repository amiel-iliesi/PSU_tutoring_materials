# Final Result

Because we were iterating as we went along, there's not really any changes I 
need to make to the code for this final step!

I've ran the program one last time and verified the run-time behavior against 
the PDF, and everything seems to be in order!

I've deleted the `plans` subdirectory, because that was just for us, and we're 
done now. The recipient of our work doesn't need to know our thought process at 
each step, even though it helped us while we were programming.

I hope you can see how helpful this process is! If we front-load our work with 
the planning stages:

1. Assessment
2. Planning
3. Structuring

Then we don't really stumble on many bugs at all as we write our code! Also, 
this style of work helps us tackle much larger and more ambitious projects than 
we could otherwise dream of!

Try and use these steps un-modified for a while, and see how they work for you. 
You will only really be able to make changes to this process after giving it a 
few strong attempts without straying too far from it. Like the scientific 
method, don't introduce too many variables at a time!

## Addendum

For the testing part specifically, I wrote a very basic test that isn't at all 
how one might write a test in practice.

The ones I wrote are functional, but they don't scale well. Look up some 
testing suites to use instead of hacking together a test like I did.

I mostly did it out of respect for your unfamiliarity with official testing 
platforms, but for Python you would benefit from using something like `pytest`. 
Every language has it's own testing suite, just search for "\[language\] 
testing suite" and the best modern approach will show up.

They have the benefit of being much easier to work with, when you have a bunch 
of test cases. And you can analyze individual lines of failure much more easily.
