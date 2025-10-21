#!/usr/bin/env python3
import sys
from parser import parse_swe_input

from solver import solve_swe_instance


def main():
    """
    Main function that reads SWE input from stdin, solves the instance,
    and prints the solution to stdout.
    """
    try:
        # Read all input from stdin
        input_data = sys.stdin.read()

        if not input_data.strip():
            print("NO")
            return

        # Parse the input
        instance = parse_swe_input(input_data)

        if instance is None:
            print("NO")
            return

        # Solve the instance
        solution = solve_swe_instance(instance)

        # Output the result
        if solution is None:
            print("NO")
        else:
            # Output the solution in the required format
            for gamma in sorted(solution.keys()):
                print(f"{gamma}:{solution[gamma]}")

    except Exception as e:
        # Any error results in NO output
        print(e)


if __name__ == "__main__":
    main()

