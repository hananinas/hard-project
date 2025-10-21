def parse_input(filename):
    with open(filename, "r") as file:
        lines = file.read().strip().split("\n")

    n = int(lines[0])
    expected = lines[1]

    patterns = []
    for i in range(2, 2 + n):
        patterns.append(lines[i])

    expansion_rules = {}
    for i in range(2 + n, len(lines)):
        if ":" in lines[i]:
            char, expansions = lines[i].split(":")
            expansion_rules[char] = expansions.split(",")

    return patterns, expansion_rules, expected


def generate_expansions(pattern, expansion_rules, limit):
    def expand_recursive(remaining, current, depth):
        if depth > limit:
            return []

        if not remaining:
            return [current]

        char = remaining[0]
        rest = remaining[1:]
        results = []

        results.extend(expand_recursive(rest, current + char, depth))

        if char in expansion_rules:
            for expansion in expansion_rules[char]:
                results.extend(expand_recursive(rest, current + expansion, depth + 1))

        return results

    expansions = expand_recursive(pattern, "", 0)
    unique_expansions = list(set(expansions))
    return (
        unique_expansions[:limit]
        if len(unique_expansions) > limit
        else unique_expansions
    )


def overlap_length(s1, s2):
    max_overlap = min(len(s1), len(s2))
    for i in range(max_overlap, 0, -1):
        if s1[-i:] == s2[:i]:
            return i
    return 0


def merge(s1, s2, overlap_len):
    if overlap_len == 0:
        return s1 + s2
    return s1 + s2[overlap_len:]


def check_contains(superstring, pattern, expansion_rules):
    expansions = generate_expansions(pattern, expansion_rules, 100)
    for exp in expansions:
        if exp in superstring:
            return True, exp
    return False, None


def superstring_with_expansion(patterns, expansion_rules, limit=100, verbose=False):
    P = patterns.copy()

    while len(P) > 1:
        best_pair = (None, None)
        best_overlap = -1
        best_merge_result = ""
        best_merge_length = float("inf")

        for i in range(len(P)):
            for j in range(len(P)):
                if i == j:
                    continue

                p_i = P[i]
                p_j = P[j]

                expansions_i = generate_expansions(p_i, expansion_rules, limit)
                expansions_j = generate_expansions(p_j, expansion_rules, limit)

                for e_i in expansions_i:
                    for e_j in expansions_j:
                        overlap_len = overlap_length(e_i, e_j)
                        merged = merge(e_i, e_j, overlap_len)
                        merged_len = len(merged)

                        if overlap_len > best_overlap or (
                            overlap_len == best_overlap
                            and merged_len < best_merge_length
                        ):
                            best_overlap = overlap_len
                            best_pair = (i, j)
                            best_merge_result = merged
                            best_merge_length = merged_len

        if best_pair[0] is not None:
            indices = sorted([best_pair[0], best_pair[1]], reverse=True)
            removed_patterns = [P[idx] for idx in sorted([best_pair[0], best_pair[1]])]
            for idx in indices:
                P.pop(idx)
            P.append(best_merge_result)
            if verbose:
                print(
                    f"Merged {removed_patterns} with overlap {best_overlap} -> {best_merge_result}"
                )
        else:
            merged = P[0] + P[1]
            P = [merged] + P[2:]

    return P[0]


def main():
    patterns, expansion_rules, expected = parse_input("test02.swe")

    print(f"Patterns: {patterns}")
    print(f"Expansion Rules: {expansion_rules}")
    print(f"Expected Result: {expected}")
    print()

    result = superstring_with_expansion(
        patterns, expansion_rules, limit=20, verbose=True
    )

    print()
    print(f"Generated Superstring: {result}")
    print(f"Length: {len(result)}")
    print(f"Expected Length: {len(expected)}")
    print(f"Match: {result == expected}")

    print("\nVerification:")
    all_covered = True
    for pattern in patterns:
        covered, expansion = check_contains(result, pattern, expansion_rules)
        all_covered = all_covered and covered
        print(f"  Pattern '{pattern}' covered: {covered}")
        if covered:
            print(f"    -> '{expansion}' found in result")

    print(f"\nAll patterns covered: {all_covered}")


if __name__ == "__main__":
    main()
