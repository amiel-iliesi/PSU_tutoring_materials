from typing import Optional

# NOTE: function status key:
# * TODO: incomplete in some capacity, or in its entirety
# * ⚠️ Untested: finished, but no test was performed for the function
# * ✅ Tested: fully completed and tested in `tests.py`


# ✅ Tested
def get_choice(options: list[str],
               prompt: str = '',
               help_str: Optional[str] = None,
               case_sensitive: bool = False) -> str:
    '''Gets a choice from the user. Is validated against supplied options,
    like a web-based dropdown menu.

    ## Arguments
    * `options`: a list of valid choices.
    * `prompt`: prompt to be displayed as an input prompt to the user.
    Prepended with `>>> ` for standardization across the program.
    * `help_str`: optional string to be displayed if the user selects an
    invalid choice (IE not present among supplied options).
    * `case_sensitive`: decides whether or not case matters for matching
    against the `options`.

    ## Returns
    The option that matched the user string.'''

    while True:
        choice = input(f'>>> {prompt}')

        for option in options:
            if case_sensitive:
                if choice == option:
                    return option
            else:
                if choice.lower() == option.lower():
                    return option

        if help_str is not None:
            print(f'*** {help_str}')


# ✅ Tested
def display_frames(scores: list[Optional[int]],
                   bowls: list[list[int]],
                   frame_index: int) -> None:
    '''Output all frame information.

    ## Arguments
    * `scores`: the list of frame scores. Entries can be `None` until score is
    calculable.
    * `bowls`: the list of frame bowls. Each frame has a list of bowls which
    can range from 1-3 based on pins knocked and which frame the user is in.
    * `frame_index`: the current frame being played, by index (0-indexed).'''

    # 1. Output bowls in this format: a|a|a where a = {1-9, X, /, -} based
    # on amount knocked and when.
    # 2. Output scores in this format: (b) where b = {N, *} based on if
    # score is known at the time or not.

    frames_strs: list[str] = []

    for index in range(frame_index+1):
        # convert scores to strings
        score = scores[index]
        score_str = str(score) if score is not None else '*'

        # convert bowls to strings (depends on whether first or second bowl...
        # a bit complicated)
        curr_bowls = bowls[index]
        bowls_strs: list[str] = []

        first_bowl = True
        pins_remaining = 10
        for bowl in curr_bowls:
            if first_bowl:  # reset pins at the start
                pins_remaining = 10

            if pins_remaining == bowl == 10 and first_bowl:  # strike
                bowls_strs.append('X')
                first_bowl = True  # strikes reset bowl status

            elif pins_remaining == bowl and not first_bowl:  # spare
                bowls_strs.append('/')
                first_bowl = True  # so do spares

            elif bowl == 0:  # miss
                bowls_strs.append('-')

                # bowl status alternates even if pins are standing/unchanged
                first_bowl = not first_bowl

            else:  # bowl is not strike, spare, or miss
                bowls_strs.append(str(bowl))

                pins_remaining -= bowl
                first_bowl = not first_bowl

        # save rendered string output for final printing later
        frames_strs.append(f'{'|'.join(bowls_strs)} ({score_str})')

    print('Scores:\n' +
          ', '.join(frames_strs))


# ✅ Tested
def get_pins_dropped(pins_remaining: int) -> int:
    '''Helper function that prompts the user for a number of pins. Does range
    and type checking for input validation.

    ## Arguments
    * `pins_remaining`: How many pins are available to be dropped.

    ## Returns
    Validated integer of how many pins have been dropped.'''
    pins_dropped: Optional[int | str] = None

    valid_pins_dropped = False

    while not valid_pins_dropped:
        pins_dropped = input('>>> pins hit: ')

        try:
            pins_dropped = int(pins_dropped)

            if pins_dropped >= 0 and pins_dropped <= 10 and\
                    pins_dropped <= pins_remaining:
                valid_pins_dropped = True
            elif pins_dropped < 0 or pins_dropped > 10:
                print(f'*** cannot drop {pins_dropped} pin(s)')
            elif pins_dropped > pins_remaining:
                print('*** not enough pins remaining to drop '
                      f'{pins_dropped} pin(s)')
        except ValueError:
            print(f'*** {pins_dropped} is not an integer')

    if not isinstance(pins_dropped, int):
        raise ValueError('pins dropped input validation failed',
                         pins_dropped)

    return pins_dropped


# ✅ Tested
def run_frame(scores: list[Optional[int]],
              bowls: list[list[int]],
              frame_index: int,
              next_score_index: int) -> int:
    '''Runs a regular frame (frames 1-9), and applies scoring rules based on
    regular scoring.

    ## Arguments
    * `scores`: the list of frame scores. Entries can be `None` until score is
    calculable.
    * `bowls`: the list of frame bowls. Each frame has a list of bowls which
    can range from 1-3 based on pins knocked and which frame the user is in.
    * `frame_index`: the current frame being played, by index (0-indexed).
    * `next_score_index`: the next index that needs its score updated. If it
    equals the `frame_index`, no scoring has been deferred.

    ## Returns
    Updated `next_score_index` value.'''

    if frame_index not in range(0, 9):
        raise ValueError('`run_frame()` not defined for frame index '
                         f'of {frame_index}')

    pins_remaining = 10

    # 1. allow user to bowl up to 2 bowls.
    for bowl_index in range(2):
        # 2. display current frame count and bowl number.
        print(f'Frame {frame_index+1}: bowl {bowl_index+1}')

        # 3. ask user for how many pins were knocked down.
        # 3.a. validate that pin knocked amounts make sense; total
        # cant be more than 10, and no negative amounts allowed.
        pins_dropped = get_pins_dropped(pins_remaining)
        pins_remaining -= pins_dropped

        bowls[frame_index].append(pins_dropped)

        # 4. if all pins were knocked down, finish bowls early.
        if pins_remaining == 0:
            break

    # 5. update scores.
    # 5.a. update all deferred scores, up to current score.
    # 5.b. save index of last score unable to be calculated, or next frame if
    # all scoring was successful.
    next_score_index = calculate_score(scores,
                                       bowls,
                                       frame_index,
                                       next_score_index)

    return next_score_index


# ✅ Tested
def run_frame_last(scores: list[Optional[int]],
                   bowls: list[list[int]],
                   next_score_index: int) -> None:
    '''Runs the final frame according to it's own special rules: 3 bowls and
    omission of bonus points from spares and strikes.

    ## Arguments
    * `scores`: the list of frame scores. Entries can be `None` until score is
    calculable.
    * `bowls`: the list of frame bowls. Each frame has a list of bowls which
    can range from 1-3 based on pins knocked and which frame the user is in.
    * `next_score_index`: the next index that needs its score updated. If it
    equals the `frame_index`, no scoring has been deferred.'''

    pins_remaining = 10
    # 1. The user *will* bowl exactly 3 times.
    for bowl_index in range(3):
        # 2. display current frame count and bowl number.
        print(f'Frame 10: bowl {bowl_index+1}')

        # 3. ask user for how many pins were knocked down.
        # 3.a. validate that pin knocked amounts make sense; total cant be more
        # than 10, and no negative amounts allowed.
        pins_dropped = get_pins_dropped(pins_remaining)
        pins_remaining -= pins_dropped

        bowls[9].append(pins_dropped)

        # 3.b. if the amount bowled is exactly 10, the count is reset,
        # EG: `3|/|X` is possible on frame 10.
        if pins_remaining == 0:
            pins_remaining = 10

    # 4. update scores.
    # 4.a. update all deferred scores, up to current score.
    next_score_index = calculate_score(scores,
                                       bowls,
                                       8,
                                       next_score_index)

    if scores[8] is None:
        raise ValueError('Failed to update previous scores for final frame.')

    scores[9] = scores[8] + sum(bowls[9])


# ✅ Tested
def get_next_bowls(bowls: list[list[int]],
                   curr_frame: int,
                   N: int) -> Optional[int]:
    '''Returns the sum of the next `N` bowls, after the given frame.

    ## Arguments
    * `bowls`: the list of frame bowls. Each frame has a list of bowls which
    can range from 1-3 based on pins knocked and which frame the user is in.
    * `curr_frame`: the current frame the request came from. The scores are
    fetched from the **following** frames.
    * `N`: the number of bowls to sum.

    ## Returns
    Either:
    * `int`: the sum of the bowls, if `N` bowls were available.
    * `None`: if `N` bowls were **not** available.'''
    next_bowls_total = 0
    next_bowls_count = 0

    # if the square bracket syntax below is confusing, search up
    # "index slicing"
    for bowl_frame in bowls[curr_frame+1:]:
        for bowl_amount in bowl_frame:
            next_bowls_total += bowl_amount
            next_bowls_count += 1

            # we found the amount we needed, let's leave
            if next_bowls_count == N:
                break

        # ...keep exiting up the nested loops stack
        if next_bowls_count == N:
            break

    if next_bowls_count == N:
        return next_bowls_total
    else:
        return None


# ✅ Tested
def calculate_score(scores: list[Optional[int]],
                    bowls: list[list[int]],
                    frame_index: int,
                    next_score_index: int) -> int:
    '''Calculates the score of a bowl in a regular frame (frames 1-9),
    accounts for spare and strike bonuses. Stores result in-place in `scores`.

    ## Arguments
    * `scores`: the list of frame scores. Entries can be `None` until score is
    calculable.
    * `bowls`: the list of frame bowls. Each frame has a list of bowls which
    can range from 1-3 based on pins knocked and which frame the user is in.
    * `frame_index`: the current frame being played, by index (0-indexed).
    * `next_score_index`: the next index that needs its score updated. If it
    equals the `frame_index`, no scoring has been deferred.

    ## Returns
    Updated `next_score_index` value.'''

    if frame_index not in range(0, 9):
        raise ValueError('`calculate_score` requires a `frame_index` in the '
                         'range of [0..8]')

    # 1. in a loop, catch the scoring back up to the current index (as far as
    # we can).
    for i in range(next_score_index, frame_index+1):
        # 1.a. get the previous score.
        previous_score: int
        if next_score_index > 0:
            x = scores[next_score_index-1]
            if x is None:
                raise ValueError('scores before `next_score_index` should '
                                 'be preceded by known scores',
                                 scores,
                                 next_score_index)
            previous_score = x
        else:
            previous_score = 0

        # 1.b. update the current unknown frame.
        # 1.b.i. if we bowled a spare or strike, get the next 1-2 bowls as
        # bonus.
        strike = bowls[i][0] == 10
        spare = sum(bowls[i]) == 10

        bonus = 0
        if strike:
            x = get_next_bowls(bowls, i, 2)

            # We can't calculate score yet, we dont have enough bowls
            # available to us. We need to leave.
            if x is None:
                break
            else:
                bonus = x
        elif spare:
            x = get_next_bowls(bowls, i, 1)

            if x is None:
                break
            else:
                bonus = x

        scores[i] = previous_score + sum(bowls[i]) + bonus

        # 1.d. update `next_score_index` to account for the scores array having
        # been updated.
        next_score_index = i+1

    # 2. return the index for the next calculation to resume from next
    # time.
    return next_score_index


# ✅ Tested
def calculate_score_last_frame(scores: list[Optional[int]],
                               bowls: list[list[int]],
                               next_score_index: int) -> None:
    '''Calculates the score of a bowl in a regular frame (frames 1-9),
    accounts for spare and strike bonuses. Stores result in-place in `scores`.

    ## Arguments
    * `scores`: the list of frame scores. Entries can be `None` until score is
    calculable.
    * `bowls`: the list of frame bowls. Each frame has a list of bowls which
    can range from 1-3 based on pins knocked and which frame the user is in.
    * `next_score_index`: the next index that needs its score updated. If it
    equals the `frame_index`, no scoring has been deferred.'''

    # 1. catch the previous scores back up; ensure they're calculated.

    # index of 8 is frame #9, the last normal scoring frame
    next_score_index = calculate_score(scores, bowls, 8, next_score_index)

    previous_score = scores[8]

    if previous_score is None:
        raise ValueError('score calculation catch-up for final frame, failed')

    # 2. use the special non-bonus rules for this final frame to update the
    # scores list.

    # it's actually a lot easier, since there's no bonus
    scores[9] = previous_score + sum(bowls[9])


# ✅ Tested
def run_game() -> None:
    '''Runs a single instance of a standard bowling game.'''

    # 1. initialize all our lists and variables to be shared between frames.
    scores: list[Optional[int]] = [None, None, None, None, None,
                                   None, None, None, None, None]

    bowls: list[list[int]] = [[], [], [], [], [], [], [], [], [], []]

    next_score_index = 0

    # 2. for 9 frames:
    for i in range(9):
        # 2.a. run a regular frame.
        next_score_index = run_frame(scores, bowls, i, next_score_index)

        print()
        display_frames(scores, bowls, i)

    # 3. for the last frame:
    # 3.a. run a special final frame.
    run_frame_last(scores, bowls, next_score_index)

    print()
    display_frames(scores, bowls, 9)

    # 4. output final score to the user.
    final_score = scores[-1]
    if final_score is None:
        raise ValueError('final score is unknown; should be calculable by the '
                         'end of the game.')

    print(f'final score: {final_score}')


# ✅ Tested
def menu_main() -> None:
    '''Runs the main menu.'''

    # 1. in a loop, until quit:
    while True:
        # 1.a. present options to user: run game, quit.
        print('Main Menu:\n'
              '1. Run game.\n'
              '2. Quit.')

        # 1.b. get validated input, has to be one of the options.
        choice = get_choice(['1', '2'],
                            help_str='enter one of the menu options')
        print()

        # 1.c. if run game, call the run game function
        if choice == '1':
            run_game()
        if choice == '2':
            print('Goodbye!')
            break


if __name__ == '__main__':
    menu_main()
