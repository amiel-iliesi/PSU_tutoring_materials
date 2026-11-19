from typing import Optional


# TODO
def get_choice(options: list[str],
               prompt: Optional[str] = None,
               help_str: Optional[str] = None,
               case_sensitive: bool = False) -> str:
    '''Gets a choice from the user. Is validated against supplied options,
    like a web-based dropdown menu.

    ## Arguments
    * `options`: a list of valid choices.
    * `prompt`: optional prompt to be displayed as an input prompt to the user.
    Prepended with `>>>` for standardization across the program.
    * `help_str`: optional string to be displayed if the user selects an
    invalid choice (IE not present among supplied options).
    * `case_sensitive`: decides whether or not case matters for matching
    against the `options`.

    ## Returns
    The option that matched the user string.'''

    raise NotImplementedError


# TODO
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

    raise NotImplementedError


# TODO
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

    # 1. allow user to bowl up to 2 bowls.
    # 2. display current frame count and bowl number.
    # 3. ask user for how many pins were knocked down.
    # 3.a. validate that pin knocked amounts make sense; total cant be more
    # than 10, and no negative amounts allowed.
    # 4. if all pins were knocked down, finish bowls early.
    # 5. update scores.
    # 5.a. update all deferred scores, up to current score.
    # 5.b. save index of last score unable to be calculated, or next frame if
    # all scoring was successful.

    raise NotImplementedError


# TODO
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

    # 1. The user *will* bowl exactly 3 times.
    # 2. display current frame count and bowl number.
    # 3. ask user for how many pins were knocked down.
    # 3.a. validate that pin knocked amounts make sense; total cant be more
    # than 10, and no negative amounts allowed.
    # 3.b. if the amount bowled is exactly 10, the count is reset, EG: `3|/|X`
    # is possible on frame 10.
    # 4. update scores.
    # 4.a. update all deferred scores, up to current score.

    raise NotImplementedError


# TODO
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

    raise NotImplementedError


# TODO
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

    raise NotImplementedError


# TODO
def run_game() -> None:
    '''Runs a single instance of a standard bowling game.'''

    # 1. initialize all our lists and variables to be shared between frames.
    # 2. for 9 frames:
    # 2.a. run a regular frame.
    # 3. for the last frame:
    # 3.a. run a special final frame.
    # 4. output final score to the user.

    raise NotImplementedError


# TODO
def menu_main() -> None:
    '''Runs the main menu.'''

    # 1. in a loop, until quit:
    # 1.a. present options to user: run game, quit.
    # 1.b. get validated input, has to be one of the options.
    # 1.c. if run game, call the run game function

    raise NotImplementedError


if __name__ == '__main__':
    menu_main()
