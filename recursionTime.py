def factorial(n, depth=0):
    print(" " * depth + f"Call: factorial({n})")  
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1, depth + 2)


# Example usage
num = 5
result = factorial(num)
print(f"Factorial of {num} = {result}")