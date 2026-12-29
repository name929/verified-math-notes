"""A certificate for the 25 crossing tiles in Puzzling Stack Exchange 126645.
Python 3 standard library only. A tile is written row by row, 1 = black.
"""
from collections import Counter
from itertools import product

BOARD = """
100011001 001101110 100100011 000001110 000100010
001010010 110001010 011100011 110011101 010100110
010001011 010110101 011010101 101010101 110010100
011010001 101001110 101110010 101010001 100010100
001010100 110001000 010101000 001110000 100010000
"""


def rotate(t):
    return ''.join(t[i] for i in (6, 3, 0, 7, 4, 1, 8, 5, 2))


def flip_colors(t):
    return t.translate(str.maketrans('01', '10'))


def canonical(t):
    variants = []
    for _ in range(4):
        variants.extend((t, flip_colors(t)))
        t = rotate(t)
    return min(variants)


def crossings(t):
    return sum(''.join(t[k+j] for j in (0, 1, 3, 4)) in ('0110', '1001')
               for k in (0, 1, 3, 4))


def edges(t):
    return t[:3], t[2::3], t[6:], t[::3]


def check():
    classes = {canonical(t) for t in map(''.join, product('01', repeat=9))
               if crossings(t)}
    assert len(classes) == 25
    # The number of monochrome sides is invariant under rotation and
    # simultaneous exchange of the two colors.
    tally = Counter(sum(e in ('000', '111') for e in edges(t)) for t in classes)
    assert tally == {0: 13, 1: 10, 2: 2}
    lower = 16 - (tally[1] + tally[2])
    board = [line.split() for line in BOARD.strip().splitlines()]
    assert len(board) == 5 and all(len(row)==5 for row in board)
    assert all(len(t)==9 and set(t)<={'0','1'} for row in board for t in row)
    assert {canonical(t) for row in board for t in row} == classes
    for r, c in product(range(5), repeat=2):
        top, right, bottom, left = edges(board[r][c])
        if c:
            assert left == edges(board[r][c-1])[1]
        if r:
            assert top == edges(board[r-1][c])[2]
    rim = [(r+1, c+1) for r, c in product(range(15), repeat=2)
           if (r in (0,14) or c in (0,14))
           and board[r//3][c//3][3*(r%3)+c%3]=='1']
    assert len(rim) == lower == 4
    print('Classes: 25, monochrome-side histogram:', dict(sorted(tally.items())))
    print('All 40 internal seams agree. Minimum black cells on rim:', lower)
    print('One-based positions (row, column):', rim)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O to keep all checks enabled.')
    check()
