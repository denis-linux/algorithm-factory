#!/usr/bin/env python3
"""Balanced ternary stream (-1, 0, +1). Ctrl+C to stop."""
import argparse
import itertools
import random
import time


def generate(mode='cycle'):
    if mode == 'cycle':
        yield from itertools.cycle((-1, 0, 1))
    elif mode == 'swing':
        yield from itertools.cycle((-1, 0, 1, 0))
    else:
        while True:
            yield random.choice((-1, 0, 1))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--mode', choices=['cycle', 'swing', 'random'], default='cycle')
    p.add_argument('--delay', type=float, default=0.1)
    p.add_argument('--count', type=int, default=0, help='0 means unlimited')
    a = p.parse_args()
    if not 0 <= a.delay < float('inf') or a.count < 0:
        p.error('delay must be finite and nonnegative; count must be nonnegative')
    stream = generate(a.mode)
    if a.count:
        stream = itertools.islice(stream, a.count)
    try:
        for value in stream:
            print(f'{value:+d}' if value else '0', flush=True)
            if a.delay:
                time.sleep(a.delay)
    except (KeyboardInterrupt, BrokenPipeError):
        pass


if __name__ == '__main__':
    main()
