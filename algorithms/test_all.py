import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "algorithms"))

import greedy
import randomized_greedy
import recursive_backtracking
import linear_program
import linear_program_better_selection
import optimized_greedy


def main():
    print("\n" + "=" * 60)
    print("GREEDY ALGORITHM")
    print("=" * 60)
    greedy.main()

    print("\n" + "=" * 60)
    print("RANDOMIZED GREEDY ALGORITHM")
    print("=" * 60)
    randomized_greedy.main()

    print("\n" + "=" * 60)
    print("OPTIMIZED GREEDY ALGORITHM")
    print("=" * 60)
    optimized_greedy.main()

    print("\n" + "=" * 60)
    print("RECURSIVE BACKTRACKING ALGORITHM")
    print("=" * 60)
    recursive_backtracking.main()

    print("\n" + "=" * 60)
    print("LINEAR PROGRAM ALGORITHM")
    print("=" * 60)
    linear_program.main()

    print("\n" + "=" * 60)
    print("LINEAR PROGRAM BETTER SELECTION ALGORITHM")
    print("=" * 60)
    linear_program_better_selection.main()


if __name__ == "__main__":
    main()
