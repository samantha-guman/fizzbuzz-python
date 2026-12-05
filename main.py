"""Generate the classic FizzBuzz sequence."""


def fizzbuzz(number: int) -> str:
    """Return the FizzBuzz label for an integer."""
    if number % 15 == 0:
        return "FizzBuzz"
    if number % 3 == 0:
        return "Fizz"
    if number % 5 == 0:
        return "Buzz"
    return str(number)


def main(limit: int = 1000) -> None:
    """Print the sequence from 1 through limit."""
    for number in range(1, limit + 1):
        print(fizzbuzz(number))


if __name__ == "__main__":
    main()
