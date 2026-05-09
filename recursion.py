# Part I - Fibonacci Sequence
def fibonacci(n):
    # base cases: these stop the recursion
    if n == 0:
        return 0
    if n == 1:
        return 1

    # recursive case:
    # add the two previous fibonacci numbers
    return fibonacci(n - 1) + fibonacci(n - 2)


# Part II - Euclid's GCD Algorithm
def gcd(a, b):
    # base case:
    # if b is 0, then a is the greatest common divisor
    if b == 0:
        return a

    # recursive case:
    # call gcd again using b and the remainder of a divided by b
    return gcd(b, a % b)


# Part III - Recursive String Comparison
def compareTo(s1, s2):
    # if both strings are empty, they are the same
    if s1 == "" and s2 == "":
        return 0

    # if s1 is empty first, then it is smaller
    if s1 == "":
        return -1

    # if s2 is empty first, then s1 is bigger
    if s2 == "":
        return 1

    # compare the first character of each string
    if s1[0] != s2[0]:
        # ord() turns a character into its number value
        # this lets us return negative, zero, or positive
        return ord(s1[0]) - ord(s2[0])

    # if the first characters match, compare the rest of the strings
    return compareTo(s1[1:], s2[1:])


# This section is just for testing the functions.
# It only runs when this file is run directly.
if __name__ == "__main__":
    print("Fibonacci Tests")
    print("fibonacci(0):", fibonacci(0))   # should be 0
    print("fibonacci(1):", fibonacci(1))   # should be 1
    print("fibonacci(6):", fibonacci(6))   # should be 8
    print("fibonacci(7):", fibonacci(7))   # should be 13

    print("\nGCD Tests")
    print("gcd(48, 18):", gcd(48, 18))    # should be 6
    print("gcd(54, 24):", gcd(54, 24))    # should be 6
    print("gcd(10, 0):", gcd(10, 0))      # should be 10
    print("gcd(7, 3):", gcd(7, 3))        # should be 1

    print("\nString Comparison Tests")
    print("compareTo('hello', 'hello'):", compareTo("hello", "hello"))  # should be 0
    print("compareTo('abc', 'abd'):", compareTo("abc", "abd"))          # should be negative
    print("compareTo('abe', 'abd'):", compareTo("abe", "abd"))          # should be positive
    print("compareTo('abc', 'abcd'):", compareTo("abc", "abcd"))        # should be negative
    print("compareTo('abcd', 'abc'):", compareTo("abcd", "abc"))        # should be positive