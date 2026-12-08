"""Check whether parentheses in a string are balanced and ordered."""

import argparse
import sys


def valid_parentheses(text):
    depth = 0
    for character in text:
        if character == '(':
            depth += 1
        elif character == ')':
            depth -= 1
            if depth < 0:
                return False
    return depth == 0


def main():
    parser = argparse.ArgumentParser(description='Check the balance and order of parentheses in text.')
    parser.add_argument('text', help='text to check')
    args = parser.parse_args()
    valid = valid_parentheses(args.text)
    print('Valid' if valid else 'Invalid')
    return 0 if valid else 1


if __name__ == '__main__':
    sys.exit(main())
