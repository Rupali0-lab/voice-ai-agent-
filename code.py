Here is a simple Python script that accomplishes this task:

```python
def get_even_numbers(numbers):
    """Return a new list containing only the even numbers from the input."""
    return [num for num in numbers if num % 2 == 0]

numbers = [1, 2, 3, 4, 5, 6]
print(get_even_numbers(numbers))
```

When you run this script with the provided list of numbers, it will output:

```python
[2, 4, 6]
```

This script uses a list comprehension to create a new list that includes only the even numbers from the original input list. The `if num % 2 == 0` condition in the list comprehension is used to filter out any odd numbers.