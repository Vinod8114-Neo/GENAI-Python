def generate_numbers(n):
    for i in range(n):
        yield i

# call the generator function
for number in generate_numbers(10):
    print(number)