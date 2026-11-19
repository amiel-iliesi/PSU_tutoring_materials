# Problem Structuring

When working on new projects, sometimes the way to start can feel kind of 
aimless. In a way it's kind of the most difficult part.

In this module I'll try to give you some pointers on how to start and guide 
your progress in a new project or assignment. I'll give some examples on how 
things go wrong, and what we can do to prevent those common pitfalls.

## Naive Approach

The instinct to just "get in and solve the problem" as quickly as possible can 
get you in trouble.

The real way to succeed in these courses and make programs that are easy to 
read, bug-free, and easy to write, *all* comes down to what you do before you 
write *any* code.

Trying to code naively straight away, is like trying to create a sculpture 
without any mental picture of what you want at the end. In the end it's kind of 
shocking that it ever works at all. You'll find--for that reason--that jumping 
in straight away kind of only works for smaller projects, so it's a bad habit 
that forms when your assignments are still small.

Let's correct those habits before they become ones that stick with you.

Also allow me to correct one minor misconception you might have about planning. 
It seems like it might be a slog, and that it might be a waste of time, but 
that idea is crucially incorrect. If planning is done carefully, you could 
expect a much, *much* faster completion time for your assignments on average. 
This is on top of any other benefits that planning confers, like program 
clarity, and correctness confidence.

## The Right Way

The overarching sentiment I want you to take away is this. For any part of your 
project, you should have--in your mind--this thought:

> I totally understand what this is asking of me.

If you can't visualize the problem, then there's no point writing any code at 
all. How can you solve a problem you can't verbalize?

Now, there are practical steps we can take to improve our understanding of the 
problem, but just keep in mind, those steps are all in service of improving our 
understanding of the problems given to us.

## The Steps

Here's the practical proccess to a successful project:

1. Assessment.
2. Planning.
3. Structuring.
4. Iterating and Testing.

We'll go through each one of these, but when you've done these steps enough, 
they should become common sense to you--and you no longer will even need to 
remember them, once they become good habits.

**NOTE**: I will provide a mockup assignment with all of these steps being 
carried out so you can see what they look like in practice.

## Step 1: Assessment

I see students open the assignment PDF, or spec-sheet and just skip to the 
requirements and start implementing code. A half-skim of the homework as a 
launch point for coding is a disaster waiting to happen.

You should ideally read and re-read all tasks multiple times. A clear 
understanding is crucial to writing anything worthwhile. If the foundation 
isn't solid, forget about the results, I can predict with certainty that the 
result will be non-functional and written with much difficulty.

Instead try reading the question in stages. Note that these stages apply for 
any technical manual, research paper, or other such dense readings.

1. Skim the document, and get a feel for the general outline.
2. Read the sections quickly to get a cursory understanding of the document. 
This will give you a feel for what is being asked of you.
3. Read any points that gave you confusion and make note of them--mentally or 
physically.
4. Now, carefully read everything in order, after having a mental outline of 
the document as a whole.

Reading in this way will allow you to read any document with a mental map, and 
will keep you from feeling lost in any way.

The way you can know if you did this correctly is if your **assessment** of the 
document is solid. Or in other words, if the aphorism from before now applies:

> I totally understand what this is asking of me.

## Step 2: Planning

In the same was as step 1 with assessment, if we can create a map for our 
project, any individual step won't feel random or confusing. The goal is to 
give purpose to our steps, and make sure we understand what is happening at all 
times. Planning also confers the bonus of making our code easier to write, 
because--as you may know--breaking most problems into smaller pieces makes them 
easier to solve.

How do we plan though? Again, you'll know it when that feeling applies to you:

> I totally understand what this is asking of me.

You should understand all parts of the program before writing a single line of 
code, if you plan well enough.

But there are practical steps we can take, but they are by no means 
comprehensive. This is because proper planning varies from program-to-program, 
as well as from person-to-person. Some programs might benefit from us planning 
our steps with a flow chart, or a diagram, while others a list-outline is a 
great idea. It depends, and there's no one right answer, so it's hard to say 
what the "right way" is. But we definitely *can* create some general steps to 
follow.

1. Identify **given requirements**. If we've been given some requirements, we 
definitely have to have those in our final project, so they should be part of 
our plan.

2. Identify **dependency hierarchy**. If we are solving a problem, we can plan 
to complete the foundation first. For example, when building a house, you start 
with the foundation, and not the roof. Coding has similar challenges--so solve 
the things that should be done first, or have the least pre-requisites. This 
step can usually benefit from a diagram illustrating dependencies.

3. Identify **sub-tasks**. If we have a problem A, we may notice that it's 
actually problems B, C, and D put together. If we can split problems up in the 
planning stage, we can implement them much more easily. For example, if we want 
to find the average of a list of numbers, we can split that task into finding 
the sum, and a division.

4. Identify **components for reuse**. This is more relevant to coding 
specifically, and is an offshoot of the previous step. If we are doing the same 
task multiple times, try turning them into a function. Having re-usable code 
functions will make it less tedious to do more complicated task that invole 
those previous steps. It also makes code more readable--usually.

5. When we we've identified our core parts of the program above in steps 1-4 of 
planning, combine them to create **supplementary materials**. Create a general 
outline to follow, make diagrams of crucial algorithms and proccesses, create a 
flowchart for our program flow, create example output to try and work towards, 
etc. These will make our goal much more well defined. The number and types of 
materials to make on this stage is up to you, and depends on the project at 
hand, but you usually can't go wrong with having more.

Now those steps were kind of lengthy, but--in summary--they boil down to this 
idea:

> I have this task at hand, how can I break it down, and reframe it?

Turn the original vague, complicated problem into a series of human readable 
steps and processes. In the same way the idea of "bake cookies" is more vague 
than an actual recipe which defines the steps, if you can take out the 
guesswork, it will always make your task easier to carry out, even if it ends 
up "looking longer".

## Step 3: Structuring

After planning and creating an outline to follow, this steps is the first light 
step into coding.

Create the function prototypes you need and document their usage. Put in menus 
to structure your input and output. Create the skeleton for your code but hold 
off on implementations.

This step will be to create the skeleton for your code. It's at this step that 
any glaringly obvious misses in the planning step come up.

We might have missed some obvious helper functions we need, or missed some part 
of an algorithm. This step is an extension of planning, that bridges the gap 
into actual implementation.

There's not really any practical steps to follow, except:

* Be intentionally abstract. Only implement the top level necessities, like 
menu structure, function signatures, and basic `main()` structure.

* Code and comment your functions. Write down comments indicating what you 
should do and when. Try and begin migrating your planned outline into comments 
and documentation *within* the code.

When you're done with this step, very little should actually be implemented, 
but you should be able to read your program like an outline, or like a recipe. 
It should be human-readable what the plan is, at this stage.

## Step 4: Iteration and Testing

This isn't really a singular step, but more an idea for how to handle the 
previous 2 steps. **Planning** and **structuring** is never really finished, 
even if you finish the bulk of the planning right at the start.

Let's think of a practical example of this, to get an idea.

Imagine you're a construction company hired to lay some pipe in the ground. You 
read the "spec sheet" from the local government and begin your assessment. 
After careful consideration, your plan consists of the following outline:

```md
1. Consult surveyours to double check dig boundaries.

2. Consult municipal civil engineers to ensure digging wont disrupt power 
lines, or existing plumbing.

3. Draft contracts and hire workers.

4. Bring and rent required digging equipment: excavator, shovels, crane for the ducts.

5. Dig the hole.

6. Lay the pipe.

7. Connect to existing infrastructure.

8. Refill hole.

9. Compact and seal groundwork.

10. Fullfill outstanding contracts.
```

As a practical process this seems pretty good, however as anyone who has ever planned anything knows:

> No plan survives first contact with the enemy.

In the real world things go wrong, now imagine when you dig on step 5, you 
stumble upon archaelogical ruins, and a big boulder. You both didn't bring 
equipment to remove a boulder, and nor do you know what to do with historical 
artifacts. So now you have to **iterate** your plan and have made the following 
amendments:

```md
# Dig Amendments

1. Hire and wait on archaeological expert before continuing site preperation.

2. Pre-emptively rent and bring boulder removing equipment.

3. When archaeologist is finished, pay out contract and begin boulder removal.

4. Dig is finished, return to our original plan.
```

It's not that our original plan was wrong, but real life is messy, things can 
happen, or we can just plain forget sub-steps that we now have to implement.

Coding is the same way, so we should do the same, and amend our plans to 
incorporate new information.

As you write your code for the first time, make note of any gaps in the plan. 
Revisit and revise step 2: the plan, to account for the newfound steps. Then 
revisit and revise step 3: the program structure. Finally any additions we make 
should be tested. We can go over how to do that in a bit though.

In short, step 4 is actually.

* Step 2: plan.
* Step 3: structure.
* Step 4: implement, and test.
* Step 4a: if we deviated from the plan, then: iterate and restart from step 2.

It's a little loop, and because projects will only get larger with time, you 
may iterate many times depending on the project scope--since it's hard to plan 
for every eventuallity, especially as the program gets larger.

### Step 4: Addendum (Testing)

How do we test our implementations as we go? We don't want too many surprises 
so we should make sure our program is working as we go.

The helpful part is, if we did step 2 right, with our planning, and step 3 
right with our structuring, our code should now be structured into bite-sided 
chunks.

We can implement any of these small pieces, and test them as soon as we have a 
functional chunk of code.

This is as simple as running the code exclusively on the new pieces, and making 
sure the output matches what you expect.

Make sure that you test edge cases, make sure that weird behavior or input 
doesn't break your program. If you test your program well, you can move forward 
with the confidence that your program foundation is now strong. It's stressful 
and  can bite you in the rear--if you write a program with a shoddy foundation. 
Bugs will spring out of nowhere, and progress will grind to a halt. This idea of 
quickly moving forward and not testing things is called "tech debt", and I 
strongly urge you to look it up for some real world examples on how this type 
of thing goes wrong.

Needless to say, testing and program correctness makes sure we dont have to 
re-visit old code for when things go wrong, because now they shouldn't ever go 
wrong to begin with!

### Step 4: Addendum (Typing)

This is specific to Python, but I recommend you use Python's optional typing 
system. This is part of structuring and implementation. You can specify your 
types in Python--totally optionally, but it catches so many bugs before they 
become a problem that I never write a program without them anymore.

Here are some resources if youre curious:

* [My GitHub explainer](https://github.com/amiel-iliesi/PSU_tutoring_materials/tree/main/python/types).
* [Python Documentation on type hints](https://peps.python.org/pep-0484/).
* [GeeksForGeeks overview](https://www.geeksforgeeks.org/python/type-hints-in-python/).
* [VSCode runtime extension](https://marketplace.visualstudio.com/items?itemName=ms-python.mypy-type-checker).

## Step 5: Done!

Because step 4 is actually a loop, we should just keep planning, structuring, 
testing, and iterating until the program is done!

Most of the planning work is done in the beginning so after we get a strong 
foothold it really should be a straightforward shot to the end.

All that's left is to see this in action to get an idea for how it works!

I've structured the example so that it's just a series of numbers, 
corresponding to a step in the planning process, just read the READMEs in each 
directory to see what step is currently being carried out.
