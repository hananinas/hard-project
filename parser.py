#!/usr/bin/env python3

class SWEInstance:
    """Represents a SUPERSTRINGWITHEXPANSION instance"""
    def __init__(self):
        self.k = 0
        self.s = ""
        self.t_strings = []
        self.r_sets = {}
        self.used_gamma_symbols = set()

def parse_swe_input(input_data):
    """
    Parse SWE format input from string data
    Returns SWEInstance or None if parsing fails
    """
    lines = input_data.strip().split('\n')
    if not lines:
        return None
        
    instance = SWEInstance()
    
    try:
        # Parse k (number of t strings)
        instance.k = int(lines[0].strip())
        
        # Parse master string s
        instance.s = lines[1].strip()
        
        # Parse t strings
        t_start = 2
        t_end = t_start + instance.k
        if t_end > len(lines):
            return None
            
        instance.t_strings = [line.strip() for line in lines[t_start:t_end]]
        
        # Parse R sets
        for line in lines[t_end:]:
            line = line.strip()
            if not line:
                continue
                
            if ':' not in line:
                return None
                
            gamma, r_values = line.split(':', 1)
            gamma = gamma.strip()
            if len(gamma) != 1 or not gamma.isupper():
                return None
                
            # Split R values by comma and strip whitespace
            r_list = [r_val.strip() for r_val in r_values.split(',') if r_val.strip()]
            instance.r_sets[gamma] = r_list
            
        # Find which gamma symbols are actually used in t strings
        for t_str in instance.t_strings:
            for char in t_str:
                if char.isupper() and char in instance.r_sets:
                    instance.used_gamma_symbols.add(char)
                    
        return instance
        
    except (ValueError, IndexError):
        return None