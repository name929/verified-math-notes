"""Orbit counts for nested odd bags (MathOverflow 196419). Python 3.9+."""

from argparse import ArgumentParser


def table(nmax, kmax):
    """Return f[n][k] for 0 <= n <= nmax and 0 <= k <= kmax."""
    if nmax < 0 or kmax < 0:
        raise ValueError("limits must be nonnegative")
    f = [[0] * (kmax + 1) for _ in range(nmax + 1)]
    f[0][0] = 1
    # D[a][b] is the coefficient of x^a y^b in y d(log F)/dy.
    D = [[0] * (kmax + 1) for _ in range(nmax + 1)]
    for k in range(1, kmax + 1):
        t = 0
        for i in range(nmax + 1):
            t += f[i][k - 1]
            if i % 2 and t:
                for d in range(1, 1 + min(nmax // i, kmax // k)):
                    D[i*d][k*d] += k * t
        for n in range(1, nmax + 1):
            value = sum(D[a][b] * f[n-a][k-b]
                        for a in range(1, n+1) for b in range(1, k+1))
            f[n][k], rem = divmod(value, k)
            if rem:
                raise ArithmeticError("nonintegral orbit count")
    return f


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int, help="number of marbles")
    parser.add_argument("k", type=int, help="number of bags")
    parser.add_argument("--table", action="store_true", help="print full rectangle")
    options = parser.parse_args()
    values = table(options.n, options.k)
    if options.table:
        for n, row in enumerate(values):
            print(n, *row)
    else:
        print(values[options.n][options.k])
