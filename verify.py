"""Local reproducibility runner. No networking, no writes to the source tree."""
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse
import csv
import os
import subprocess
import sys

BASE = Path(__file__).resolve().parent
ENV = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')


def run(folder, *args, collect=False):
    cmd = [str(x) for x in args]
    print("+", folder, *cmd, flush=True)
    r = subprocess.run(cmd, cwd=BASE/folder, check=True, text=True, env=ENV,
                       stdout=subprocess.PIPE if collect else None)
    return r.stdout


def py(folder, *args):
    run(folder, sys.executable, '-B', *args)


def build(folder, source, directory):
    exe = Path(directory) / Path(source).stem
    run(folder, 'g++', '-O3', '-std=c++17', source, '-o', exe)
    return exe


def slabs(directory):
    with (BASE/'slabs/results.csv').open() as f:
        rows = list(csv.DictReader(f))
    expected = {(int(r['n']),int(r['side'])):r for r in rows}
    assert len(rows) == len(expected) == 79
    assert set(expected) == {(n,s) for n in range(1,9) for s in range(1,n*(n+1)//2+1)
                             if s**3 >= (n*(n+1)//2)**2}
    for source,key in [('boxes.cpp','box_nodes'),('skyline.cpp','skyline_nodes')]:
        exe = build('slabs', source, directory)
        seen = set()
        for n in range(1,9):
            lines = run('slabs', exe,n,collect=True).splitlines()
            for row in lines:
                if row.startswith('#'):
                    continue
                index, side, count, answer = row.split(',')
                assert int(index)==n
                point = (n,int(side))
                assert answer == ('YES' if point in {(1,1),(3,6)} else 'NO')
                if point not in expected:
                    assert int(side)**3 < (n*(n+1)//2)**2
                    continue
                assert point not in seen
                seen.add(point)
                assert expected[point][key] == count and expected[point]['tileable'] == answer
        assert seen == set(expected)


def ranking(directory):
    exe = build('ranking','rank.cpp', directory)
    with (BASE/'ranking/tournaments.csv').open() as f:
        for row in list(csv.reader(f))[1:]:
            actual = run('ranking',exe,row[0],row[1],collect=True)
            assert actual.strip().split(',') == row


def studies(full):
    py('loops', 'verify.py')
    py('index-sets', 'count.py')
    py('triangle-cut', 'certify.py')
    if full:
        with TemporaryDirectory() as tmp:
            rows = build('matchless', 'rows.cpp', tmp)
            output = run('matchless', rows, collect=True)
            counts = Path(tmp) / 'counts.txt'
            counts.write_text(output, encoding='ascii')
            py('matchless', 'check.py', counts)


def new_notes():
    for script in ('verify.py', 'crosscheck.py', 'frontier.py'):
        py('expanding-loops', script)
    py('primitive-prefixes', 'check.py')
    py('reverse-pizza', 'check.py')
    folder = 'extremal-positions'
    output = run(folder, sys.executable, '-B', 'positions.py', collect=True)
    expected = (BASE/folder/'checks.txt').read_text(encoding='utf-8')
    assert output.splitlines() == expected.splitlines()
    print(output, end='')


def further_notes(complete):
    for folder, scripts in (
            ('odd-circle', ['check.py', 'audit.py']),
            ('triangle-mean', ['contraction.py', 'limit.py']),
            ('billiard-returns', ['check.py']),
            ('short-cycles', ['verify.py']),
            ('pair-products', ['verify.py', 'crosscheck.py', 'patterns.py']),
            ('odd-bags', ['check.py']),
            ('star-dominoes', ['check.py']),
            ('three-disks', ['check.py']),
            ('window-sums', ['check.py', 'reverse.py'])):
        for script in scripts:
            py(folder, script)
    if complete:
        for folder, script, data, extra in (
                ('star-dominoes', 'star.py', 'counts.txt', ['12']),
                ('window-sums', 'terminate.py', 'records.txt', [])):
            output = run(folder, sys.executable, '-B', script, *extra, collect=True)
            expected = (BASE/folder/data).read_text(encoding='ascii')
            assert output.splitlines() == expected.splitlines()
            print(folder, data, 'verified in full')


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--full', action='store_true', help='also run the large computations')
    ap.add_argument('--ortools', action='store_true', help='also run the optional jigsaw CP-SAT test')
    ap.add_argument('--studies', action='store_true', help='only the four complete studies from 1995 to 2016')
    ap.add_argument('--new', action='store_true', help='only expanding loops, primitive prefixes, reverse pizza and extremal positions')
    ap.add_argument('--further', action='store_true', help='only the nine latest studies')
    args = ap.parse_args()
    if args.further and (args.new or args.studies or args.full or args.ortools):
        ap.error('--further runs by itself')
    if args.new and (args.studies or args.full or args.ortools):
        ap.error('--new runs by itself')
    if args.studies and (args.full or args.ortools):
        ap.error('--studies runs by itself')
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled.")
    if args.further or args.full:
        further_notes(True)
    if args.further:
        print('All nine studies passed the computational checks. See the notes for proofs.')
        return
    if args.new or args.full:
        new_notes()
    if args.new:
        print('All four new notes passed the checks. The analytic proofs are in the notes.')
        return
    studies(args.full or args.studies)
    if args.studies:
        print('All four sets of checks passed. See the notes for the analytic proofs.')
        return
    if not args.full:
        py('odd-circle', 'check.py')
        py('triangle-mean', 'contraction.py')
        py('short-cycles', 'verify.py')
    py('crossings','verify.py')
    py('digits','verify.py')
    py('jigsaw','jigsaw.py')
    py('polygon','polygon.py')
    py('slabs','side24.py')
    py('table','table.py')
    if args.full:
        py('recurrences','check.py')
        py('ranking','check.py')
        py('jigsaw','exclude.py','--full')
        py('roots','verify.py','--cross')
        with TemporaryDirectory() as tmp:
            for source in ('solve.cpp','duration.cpp'):
                run('pursuit',build('pursuit',source,tmp))
            slabs(tmp)
            ranking(tmp)
    if args.ortools:
        py('jigsaw','crosscheck.py')
    print("All selected checks finished. Analytic proofs must be read separately.")


if __name__ == '__main__':
    main()
