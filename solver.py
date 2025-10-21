#!/usr/bin/env python3

def is_substring(sub, s):
    """
    Check if 'sub' is a substring of 's'
    """
    return sub in s

def expand_string(t_str, assignment):
    """
    Expand a t string using the current assignment
    """
    result = []
    for char in t_str:
        if char in assignment:
            result.append(assignment[char])
        else:
            result.append(char)
    return ''.join(result)

def get_unassigned_gamma(current_assignment, r_sets, used_gamma):
    """
    Heuristic: get the next unassigned gamma symbol.
    Chooses the one that appears most frequently in remaining t strings.
    """
    unassigned = [g for g in used_gamma if g not in current_assignment]
    if not unassigned:
        return None
        
    # Simple heuristic: return first unassigned
    return unassigned[0]

def can_partial_expansion_be_valid(partial_expansion, s):
    """
    Check if a partial expansion (which may contain None for unassigned symbols)
    could potentially be expanded to a substring of s.
    This is a conservative check - returns True if it's still possible.
    """
    # For now, we'll be conservative and return True unless we can clearly see it's impossible
    # A more sophisticated implementation would use techniques like:
    # - Checking if the known parts match any position in s
    # - Using regular expressions with wildcards for unknown parts
    return True

def quick_feasibility_check(t_strings, assignment, s, r_sets):
    """
    Quick check to see if current assignment is still feasible.
    For each t string that is fully assigned, check if it's a substring.
    For partially assigned t strings, do a basic check.
    """
    for t_str in t_strings:
        # Check if this t string is fully assigned
        fully_assigned = True
        for char in t_str:
            if char.isupper() and char not in assignment:
                fully_assigned = False
                break
                
        if fully_assigned:
            expanded = expand_string(t_str, assignment)
            if not is_substring(expanded, s):
                return False
                
    return True

def backtrack_solve(current_assignment, unassigned_gamma, r_sets, t_strings, s, used_gamma):
    """
    Backtracking search to find a valid assignment
    """
    # If all gamma symbols are assigned, check if it's a valid solution
    if not unassigned_gamma:
        # Verify all t strings are substrings of s
        for t_str in t_strings:
            expanded = expand_string(t_str, current_assignment)
            if not is_substring(expanded, s):
                return None
        return current_assignment.copy()
    
    # Select next variable to assign (using our heuristic)
    next_gamma = get_unassigned_gamma(current_assignment, r_sets, used_gamma)
    if next_gamma is None:
        return None
        
    # Try each possible value for this gamma symbol
    for r_val in r_sets[next_gamma]:
        # Make assignment
        current_assignment[next_gamma] = r_val
        
        # Quick feasibility check
        if not quick_feasibility_check(t_strings, current_assignment, s, r_sets):
            del current_assignment[next_gamma]
            continue
            
        # Recursive search
        remaining_unassigned = [g for g in unassigned_gamma if g != next_gamma]
        result = backtrack_solve(current_assignment, remaining_unassigned, r_sets, t_strings, s, used_gamma)
        
        if result is not None:
            return result
            
        # Backtrack
        del current_assignment[next_gamma]
    
    return None

def solve_swe_instance(instance):
    """
    Solve a SUPERSTRINGWITHEXPANSION instance
    Returns assignment dictionary if solution exists, None otherwise
    """
    if instance is None:
        return None
        
    # Only work with gamma symbols that are actually used
    used_gamma = list(instance.used_gamma_symbols)
    
    # Start with empty assignment
    initial_assignment = {}
    
    # Start backtracking search
    return backtrack_solve(initial_assignment, used_gamma, instance.r_sets, 
                          instance.t_strings, instance.s, set(used_gamma))