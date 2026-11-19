# Program Outline

This is an human readable outline for the program:

1. In main menu:
    * play
    * quit
2. Ask for pins knocked per bowl. Rules:
    * 2 bowls max on frames 1-9.
    * 3 bowls on frame 10.
    * Max pins knocked on frames 1-9: 10.
    * Max pins knocked on frames 10: no max, except a non-strike can only be 
    followed up by a spare, EG: no `1|X|3`. Has to be `1|/|3`.
3. Calculate score after every frame. Note:
    * Score cannot be calculated yet, if previous frame's is not yet available.
    * Score can be unavailable as far back as 3 frames, because of consecutive 
    strikes. Easier to just keep track of the last known score's index.
4. Output score to user.
5. Loop steps 1-3 for 10 frames.
6. Output final score to user.
7. Go to step 1.
