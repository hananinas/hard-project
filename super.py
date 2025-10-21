def parse_input(filename):
    """Parse the input file and extract patterns and expansion rules."""
    with open(filename, "r") as file:
        lines = file.read().strip().split('\n')
    
    n = int(lines[0])  # Number of patterns
    expected = lines[1]  # Expected superstring (for reference)
    
    patterns = []
    for i in range(2, 2 + n):
        patterns.append(lines[i])
    
    expansion_rules = {}
    for i in range(2 + n, len(lines)):
        if ':' in lines[i]:
            char, expansions = lines[i].split(':')
            expansion_rules[char] = expansions.split(',')
    
    return patterns, expansion_rules, expected


print(parse_input("test01.swe"))