from typing import Optional
from bowling import display_frames, get_choice, calculate_score, \
    calculate_score_last_frame, get_next_bowls, get_pins_dropped, run_frame, \
    run_frame_last, run_game


def test_display_frames() -> None:
    '''Tests the `display_frames` function with hard-coded input. Output is
    visually/manually verified.'''
    # 1|4, X, -|/, 3|5, 3|0, 8|/, 5|1, 3|/, X, 3|/|X
    test_bowls: list[list[int]] = [
        [1, 4],
        [10],
        [0, 10],
        [3, 5],
        [3, 0],
        [8, 2],
        [5, 1],
        [3, 7],
        [10],
        [3, 7, 10]
    ]

    # manually calculated to match with the `test_bowls`` above
    test_scores: list[Optional[int]] = [
        5, 25, 38, 46, 49, 64, 70, 90, 110, 130
    ]

    # now we can test display frames
    print('function call:')
    display_frames(scores=test_scores, bowls=test_bowls, frame_index=9)
    print('-------------------------------------------------------------\n'
          'expected output:\n'
          'Scores:\n'
          '1|4 (5), X (25), -|/ (38), 3|5 (46), 3|- (49), 8|/ (64), 5|1 (70), '
          '3|/ (90), X (110), 3|/|X (130)')


def test_get_choice() -> None:
    '''Tests the `get_choice` utility function.'''
    get_choice(options=[str(x) for x in range(1, 11)],
               prompt='Enter a number (1-10): ',
               help_str='please enter a valid number')

    get_choice(options=['Y', 'N'],
               prompt='case in-sensitive (Y/N)?: ')

    get_choice(options=['Y', 'N'],
               prompt='case sensitive (Y/N)?: ',
               help_str='NOTE: this time it\'s case sensitive',
               case_sensitive=True)

    print('✅ get_choice passed!')


def test_calculate_score_1() -> None:
    '''The first test for `calculate_score`. This is based on the hardcoded
    test for `display_frames`'''
    scores: list[Optional[int]] = [None, None, None, None, None,
                                   None, None, None, None, None]

    bowls = [[1, 4], [10], [0, 10], [3, 5], [3, 0],
             [8, 2], [5, 1], [3, 7], [10], [3, 7, 10]]

    next_score_index = 0

    # first, make sure bounds checking is working
    try:
        next_score_index = calculate_score(scores, bowls, 9, next_score_index)
        print('***ERROR: calculate_score: bounds checking failed (9)')
    except ValueError:
        pass

    try:
        next_score_index = calculate_score(scores, bowls, -1, next_score_index)
        print('***ERROR: calculate_score: bounds checking failed (-1)')
    except ValueError:
        pass

    next_score_index = calculate_score(scores, bowls, 8, next_score_index)

    assert next_score_index == 9

    # manually calculated, should match actual
    assert scores[8] == 110

    calculate_score_last_frame(scores, bowls, next_score_index)

    assert scores[9] == 130
    print('✅ calculate_score(1) passed!')


def test_calculate_score_2() -> None:
    '''This test modifies score as it goes, and leaves some frames
    un-calculatable due to strikes and spares, to test index tracking.

    This also incidentally tests one case for `calculate_score_last`.

    Will try and simulate a real game with hard-coded frame steps.

    We will run the display function as we go to have a visual aid and test
    the display function again.'''
    scores: list[Optional[int]] = [None, None, None, None, None,
                                   None, None, None, None, None]

    bowls: list[list[int]] = [[], [], [], [], [], [], [], [], [], []]

    next_score_index = 0

    frame_index: int

    # first frame: strike
    # * next_score_index should not have moved yet
    # * first score should be unknown
    frame_index = 0

    bowls[frame_index] = [10]
    next_score_index = calculate_score(scores,
                                       bowls,
                                       frame_index,
                                       next_score_index)
    assert next_score_index == frame_index
    assert scores[frame_index] is None

    # second frame: spare
    # * first score should be calculable now
    # * second score should be unknown
    frame_index += 1

    bowls[frame_index] = [3, 7]
    next_score_index = calculate_score(scores,
                                       bowls,
                                       frame_index,
                                       next_score_index)
    assert next_score_index == frame_index
    assert scores[0] == 10 + (3 + 7)
    assert scores[frame_index] is None

    # third frame: strike
    # fourth frame: strike
    # * frame 2's spare should now be calculable
    # * the next two scores should be unknown
    frame_index += 1
    bowls[frame_index] = [10]
    next_score_index = calculate_score(scores,
                                       bowls,
                                       frame_index,
                                       next_score_index)

    frame_index += 1
    bowls[frame_index] = [10]
    next_score_index = calculate_score(scores,
                                       bowls,
                                       frame_index,
                                       next_score_index)

    assert next_score_index == 2
    assert scores[1] == scores[0] + (3 + 7) + 10
    assert scores[2] is None
    assert scores[3] is None

    # fifth frame: lets have this be a non-strike, non-spare. This should
    # allow all previous strikes to catch up.
    # * `next_score_index` should be on the next frame now, indicating we're
    # caught up
    # * all scores should reflect that, no preceeding scores should be `None`
    frame_index += 1
    bowls[frame_index] = [3, 2]
    next_score_index = calculate_score(scores,
                                       bowls,
                                       frame_index,
                                       next_score_index)

    assert next_score_index == frame_index + 1
    assert scores[2] == scores[1] + 10 + (10 + 3)
    assert scores[2] is not None
    assert scores[3] == scores[2] + 10 + (3 + 2)
    assert scores[3] is not None
    assert scores[frame_index] == scores[3] + (3 + 2)

    # frames 6 through 8: all regular bowls, in preperation for frame 9
    frame_index += 1
    bowls[frame_index] = [1, 2]
    next_score_index = calculate_score(scores,
                                       bowls,
                                       frame_index,
                                       next_score_index)

    frame_index += 1
    bowls[frame_index] = [2, 1]
    next_score_index = calculate_score(scores,
                                       bowls,
                                       frame_index,
                                       next_score_index)

    frame_index += 1
    bowls[frame_index] = [0, 1]
    next_score_index = calculate_score(scores,
                                       bowls,
                                       frame_index,
                                       next_score_index)

    # frame 9: strike (to see how it interacts with the unique 10th frame)
    frame_index += 1
    bowls[frame_index] = [10]
    next_score_index = calculate_score(scores,
                                       bowls,
                                       frame_index,
                                       next_score_index)

    # frame 10
    # * run assertions needed from before this point as well
    frame_index += 1

    assert scores[frame_index-1] is None
    assert next_score_index == frame_index-1
    assert scores[frame_index-3] is not None
    assert scores[frame_index-2] == scores[frame_index-3] + (0 + 1)

    bowls[frame_index] = [10, 3, 7]  # X | 3 | /
    calculate_score_last_frame(scores, bowls, next_score_index)

    assert all([score is not None for score in scores])
    assert scores[frame_index] == scores[frame_index-1] + (10 + 3 + 7)

    print('✅ calculate_score(2) passed!')


def test_calculate_score() -> None:
    '''Tests the `calculate_score` function.'''
    test_calculate_score_1()
    test_calculate_score_2()
    print('✅ calculate_score passed!')


def test_calculate_score_last() -> None:
    '''Tests the `calculate_score_last` function.'''

    scores: list[Optional[int]] = [None for _ in range(10)]
    next_score_index = 0

    test_bowls: list[list[int]] = [
        [1, 4],
        [10],
        [0, 10],
        [3, 5],
        [3, 0],
        [8, 2],
        [5, 1],
        [3, 7],
        [10],
        []
    ]

    test_bowls[9] = [10, 3, 7]
    calculate_score_last_frame(scores, test_bowls, next_score_index)
    assert scores[9] == scores[8] + 20

    test_bowls[9] = [10, 10, 10]
    calculate_score_last_frame(scores, test_bowls, next_score_index)
    assert scores[9] == scores[8] + 30

    test_bowls[9] = [0, 0, 0]
    calculate_score_last_frame(scores, test_bowls, next_score_index)
    assert scores[9] == scores[8] + 0

    print('✅ calculate_score_last passed!')


def test_get_next_bowls() -> None:
    '''Tests the `get_next_bowls` helper function. Uses the test bowls list
    from the `display_frames` test.'''
    test_bowls: list[list[int]] = [
        [1, 4],
        [10],
        [0, 10],
        [3, 5],
        [3, 0],
        [8, 2],
        [5, 1],
        [3, 7],
        [10],
        [3, 7, 10]
    ]

    incomplete_bowls: list[list[int]] = [
        [1, 4], [10], [9], [], [], [], [], [], [], []
    ]

    assert get_next_bowls(bowls=test_bowls, curr_frame=0, N=1) == 10
    assert get_next_bowls(bowls=test_bowls, curr_frame=0, N=3) == 20
    assert get_next_bowls(bowls=test_bowls, curr_frame=8, N=3) == 20
    assert get_next_bowls(bowls=test_bowls, curr_frame=8, N=4) is None

    assert get_next_bowls(bowls=incomplete_bowls, curr_frame=1, N=1) == 9
    assert get_next_bowls(bowls=incomplete_bowls, curr_frame=1, N=2) is None

    print('✅ get_next_bowls passed!')


def test_get_pins_dropped() -> None:
    '''Tests the helper validation function `get_pins`.'''
    pins_remaining = 10
    print('10 pins remaining')
    pins_dropped = get_pins_dropped(10)

    assert pins_dropped >= 0 and pins_dropped <= 10 and\
        pins_dropped <= pins_remaining
    assert pins_remaining >= 0 and pins_remaining <= 10

    pins_remaining -= pins_dropped

    print(f'{pins_remaining} pin(s) remaining')
    pins_dropped = get_pins_dropped(pins_remaining)

    assert pins_dropped >= 0 and pins_dropped <= 10 and\
        pins_dropped <= pins_remaining
    assert pins_remaining >= 0 and pins_remaining <= 10

    pins_remaining -= pins_dropped

    assert pins_remaining >= 0

    print('✅ get_pins_dropped passed!')


def test_run_frame() -> None:
    '''Tests the `run_frame` function.'''
    scores: list[Optional[int]] = [None for _ in range(10)]

    next_score_index = 0

    test_bowls: list[list[int]] = [
        [1, 4],
        [10],
        [0, 10],
        [3, 5],
        [3, 0],
        [8, 2],
        [5, 1],
        [3, 7],
        [],
        []
    ]

    next_score_index = calculate_score(scores,
                                       test_bowls,
                                       7,
                                       next_score_index)

    next_score_index = run_frame(scores, test_bowls, 8, next_score_index)

    assert len(test_bowls[8]) != 0
    assert 0 <= sum(test_bowls[8]) <= 10

    print('✅ run_frame passed!')


def test_run_frame_last() -> None:
    '''Tests the `run_frame_last` function.'''
    scores: list[Optional[int]] = [None for _ in range(10)]

    next_score_index = 0

    test_bowls: list[list[int]] = [
        [1, 4],
        [10],
        [0, 10],
        [3, 5],
        [3, 0],
        [8, 2],
        [5, 1],
        [3, 7],
        [10],
        []
    ]

    run_frame_last(scores, test_bowls, next_score_index)

    assert all([score is not None for score in scores])
    assert all(len(bowl_frame) > 0 for bowl_frame in test_bowls)
    assert all(0 <= sum(bowl_frame) <= 10 for bowl_frame in test_bowls[:-1])
    assert 0 <= sum(test_bowls[-1]) <= 30

    print('✅ run_frame_last passed!')


def test_run_game() -> None:
    '''Tests the `run_game` function.'''
    run_game()
    print('✅ run_game passed!')


if __name__ == '__main__':
    # test_get_pins_dropped()
    # test_run_frame()
    # test_run_frame_last()
    test_run_game()
