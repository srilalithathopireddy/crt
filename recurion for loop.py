def print_numbers(n):
    if n > 5:
        return

    print(n, end=" ")
    print_numbers(n + 1)

print_numbers(1)