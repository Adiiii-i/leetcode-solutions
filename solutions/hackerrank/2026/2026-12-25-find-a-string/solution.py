# Find a string (https://www.hackerrank.com/challenges/find-a-string/problem)

def count_substring(string, sub_string):
    if not sub_string:
        return 0
    return sum(
        1
        for i in range(len(string) - len(sub_string) + 1)
        if string.startswith(sub_string, i)
    )
