"""Checks for the minimal divergent block question (2011)."""
from itertools import pairwise, permutations, product

from verify import ALPHABET, DIGIT_PAIRS, no_eights, step


def right(w):
    return w[0] + ''.join(DIGIT_PAIRS[p] for p in pairwise(w))


def front(w):
    return w[:4].split('0')[0]


def main():
    if not __debug__:
        raise RuntimeError('Use Python with assertions enabled.')
    triples = {str(i) for i in range(100, 1000) if not no_eights(str(i), 24)}
    assert len(triples) == 225
    assert min(w for w in triples if all(''.join(v) in triples
                                         for v in permutations(w))) == '279'
    print('225 divergent triples, first robust under all permutations: 279')

    for d, x in product('2346789', ALPHABET):
        w = d + x
        for t in range(25):
            if '888' in w:
                break
            if t < 24:
                w = right(w)
        assert '888' in w

    choices = {'5' + ''.join(a) for k in range(4)
               for a in product(ALPHABET, repeat=k)}
    counts = [len(choices)]
    for _ in range(5):
        choices = {front(right(w)) for w in choices}
        counts.append(len(choices))
    assert choices == {'5', '51', '525', '55'}
    assert {front(right(w)) for w in choices} == choices
    print('63 pairs force 888. Prefix counts:', *counts)

    for m in range(4, 40, 2):
        w = '49' + '1' * m + '5'
        assert not no_eights(w, m+15)
        for u in (w[1:], w[:-1]):
            for _ in range(m + 4):
                u = step(u)
            assert u == '0'
    print('Minimal divergent family checked for even m from 4 to 38.')


if __name__ == '__main__':
    main()
