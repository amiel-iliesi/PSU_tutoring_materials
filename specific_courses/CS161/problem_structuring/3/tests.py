from typing import Optional
from bowling import display_frames, get_choice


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
    get_choice(options=[str(x) for x in range(1, 11)],
               prompt='Enter a number (1-10): ',
               help_str='please enter a valid number')

    get_choice(options=['Y', 'N'],
               prompt='case in-sensitive (Y/N)?: ')

    get_choice(options=['Y', 'N'],
               prompt='case sensitive (Y/N)?: ',
               help_str='NOTE: this time it\'s case sensitive',
               case_sensitive=True)


if __name__ == '__main__':
    # test_display_frames()
    test_get_choice()
