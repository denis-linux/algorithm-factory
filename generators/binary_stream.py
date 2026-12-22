#!/usr/bin/env python3
"""Continuous binary stream: alternating or random. Ctrl+C to stop."""
import argparse
import itertools
import random
import time


def generate(mode='alternate'):
    if mode == 'alternate':
        yield from itertools.cycle((1, 0))
    else:
        while True:
            yield random.getrandbits(1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mode', choices=['alternate', 'random'], default='alternate')
    parser.add_argument('--delay', type=float, default=0.1, help='Seconds between bits')
    parser.add_argument('--count', type=int, default=0, help='Number of bits; 0 means unlimited')
    args = parser.parse_args()
    if not 0 <= args.delay < float('inf') or args.count < 0:
        parser.error('delay must be finite and nonnegative; count must be nonnegative')
    stream = generate(args.mode)
    if args.count:
        stream = itertools.islice(stream, args.count)
    try:
        for bit in stream:
            print(bit, end='', flush=True)
            if args.delay:
                time.sleep(args.delay)
    except KeyboardInterrupt:
        pass
    except BrokenPipeError:
        return
    print()


if __name__ == '__main__':
    main()
