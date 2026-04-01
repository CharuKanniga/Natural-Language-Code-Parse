# parser.py — Core NL to Code Logic

import re
from patterns import patterns

def extract_numbers(text):
    return re.findall(r'\d+', text)

def extract_words(text):
    # Extract words that look like variable names
    words = re.findall(r'\b[a-zA-Z_][a-zA-Z0-9_]*\b', text)
    stopwords = ["print","check","find","swap","declare",
                 "integer","float","read","input","value",
                 "numbers","from","to","if","is","even",
                 "odd","sum","factorial","reverse","string",
                 "the","a","an","of","and"]
    return [w for w in words if w.lower() not in stopwords]

def match_pattern(sentence):
    sentence_lower = sentence.lower()

    for pattern in patterns:
        # Check if all keywords match
        if all(k in sentence_lower for k in pattern["keywords"]):
            numbers = extract_numbers(sentence)
            variables = extract_words(sentence)
            
            template = pattern["template"]
            
            # Fill numbers first
            for i, num in enumerate(numbers):
                template = template.replace(f"{{{i}}}", num)
            
            # Fill remaining placeholders with variable names
            for i, var in enumerate(variables):
                template = template.replace(f"{{{i}}}", var)

            # If any placeholder still left unfilled
            template = re.sub(r'\{\d+\}', 'x', template)

            return template

    return "// Could not understand. Try:\n// 'Print numbers from 1 to 10'\n// 'Check if 4 is even'\n// 'Find sum from 1 to 100'"


def get_tokens(sentence):
    """Show tokens from the NL sentence"""
    words = sentence.strip().split()
    tokens = []
    for word in words:
        word_clean = word.strip(".,?!")
        if word_clean.isdigit():
            tokens.append(f"[NUMBER: {word_clean}]")
        elif word_clean.lower() in ["print","check","find","swap",
                                     "declare","read","reverse","factorial"]:
            tokens.append(f"[KEYWORD: {word_clean}]")
        else:
            tokens.append(f"[WORD: {word_clean}]")
    return " → ".join(tokens)