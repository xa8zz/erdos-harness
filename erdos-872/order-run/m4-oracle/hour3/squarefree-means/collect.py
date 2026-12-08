#!/usr/bin/env python3
import argparse
import csv
from math import floor, log
import sys

from run import COLUMNS, evaluate


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('solver')
    parser.add_argument('cases', nargs='+', help='N:B or N:dynamic (floor(log(log N)))')
    args = parser.parse_args()
    writer = csv.DictWriter(sys.stdout, COLUMNS)
    writer.writeheader()
    for item in args.cases:
        n, b = item.split(':')
        n = int(n)
        b = (floor(log(log(n))) if n > 1 else 0) if b == 'dynamic' else int(b)
        writer.writerow(evaluate(args.solver,n,b))
        sys.stdout.flush()
