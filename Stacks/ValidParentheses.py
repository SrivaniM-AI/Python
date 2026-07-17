def is_valid_parentheses(text):
    stack = []
    bracket_match = {"]":"[",")":"(","}":"{"}
    
    for ch in text:
        if ch in bracket_match:
            top_elem = stack.pop() if stack else "-1"
            if bracket_match[ch] != top_elem:
                return False
        else:
            stack.append(ch)
    return not stack

print(is_valid_parentheses("()"))