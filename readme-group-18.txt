Group 18

COMPILATION AND RUNNING INSTRUCTIONS:

This implementation is written in Python 3 and requires no additional dependencies.

1. Ensure you have Python 3.6 or later installed on your system.

2. To run the solver:

   python3 main.py < input_file.swe

   OR

   cat input_file.SWE | python3 main.py

3. The program will read from standard input and write to standard output.

4. Required files:
   - main.py (entry point)
   - parser.py (input parsing)
   - solver.py (backtracking solver)

5. The output will be either:
   - A solution in the format "GAMMA:value" for each gamma symbol, OR
   - "NO" if no solution exists or if the input is malformed.

EXAMPLE:

For the provided test01.SWE file, run:
   python3 main.py < test01.SWE

The solver uses a backtracking algorithm with feasibility pruning to efficiently solve the problem. It handles all valid .SWE format inputs as specified in the project description.

TESTING:

The code has been tested on the provided test cases and should correctly solve all valid instances. Any malformed input or unsolvable instance will result in "NO" output.