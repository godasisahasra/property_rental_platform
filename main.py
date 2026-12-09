
from fastapi import FastAPI, HTTPException

app = FastAPI()


# 1. Get Student Details
@app.get("/student")
def get_student(name: str):
    return {
        "message": "Student details retrieved successfully",
        "name": name
    }


# 2. Get Employee Details
@app.get("/employee/{employee_id}")
def get_employee(employee_id: int):
    return {
        "employee_id": employee_id,
        "name": "John",
        "department": "IT"
    }


# 3. Calculate Square
@app.get("/square/{number}")
def calculate_square(number: int):
    return {
        "number": number,
        "square": number * number
    }


# 4. Calculate Addition
@app.get("/add")
def calculate_addition(number1: int, number2: int):
    return {
        "number1": number1,
        "number2": number2,
        "sum": number1 + number2
    }


# 5. Calculate Area of Rectangle
@app.get("/rectangle/{length}/{width}")
def rectangle_area(length: int, width: int):
    return {
        "length": length,
        "width": width,
        "area": length * width
    }


# 6. Display Product Details
@app.get("/product/{product_id}")
def get_product(product_id: int, category: str):
    return {
        "product_id": product_id,
        "category": category
    }


# 7. Calculate Age
@app.get("/age")
def calculate_age(birth_year: int):
    return {
        "birth_year": birth_year,
        "age": 2026 - birth_year
    }


# 8. Check Even or Odd
@app.get("/even-odd/{number}")
def check_even_odd(number: int):
    if number % 2 == 0:
        result = "Even Number"
    else:
        result = "Odd Number"

    return {
        "number": number,
        "result": result
    }


# 9. Generate Fibonacci Series
@app.get("/fibonacci/{n}")
def fibonacci(n: int):
    if n < 0:
        raise HTTPException(
            status_code=400,
            detail="Number of terms cannot be negative"
        )

    series = []
    a, b = 0, 1

    for i in range(n):
        series.append(a)
        a, b = b, a + b

    return {
        "terms": n,
        "fibonacci_series": series
    }


# 10. Check Prime Number
@app.get("/prime/{number}")
def check_prime(number: int):
    if number < 2:
        result = "Not a Prime Number"
    else:
        is_prime = True

        for i in range(2, int(number ** 0.5) + 1):
            if number % i == 0:
                is_prime = False
                break

        if is_prime:
            result = "Prime Number"
        else:
            result = "Not a Prime Number"

    return {
        "number": number,
        "result": result
    }


# 11. Check Palindrome Number
@app.get("/palindrome/{number}")
def check_palindrome(number: int):
    original = str(number)

    if original == original[::-1]:
        result = "Palindrome"
    else:
        result = "Not a Palindrome"

    return {
        "number": number,
        "result": result
    }


# 12. Reverse a Number
@app.get("/reverse/{number}")
def reverse_number(number: int):
    reversed_number = int(str(abs(number))[::-1])

    if number < 0:
        reversed_number = -reversed_number

    return {
        "number": number,
        "reversed_number": reversed_number
    }


# 13. Count Digits in a Number
@app.get("/count-digits/{number}")
def count_digits(number: int):
    digit_count = len(str(abs(number)))

    return {
        "number": number,
        "digit_count": digit_count
    }


# 14. Find Factorial
@app.get("/factorial/{number}")
def calculate_factorial(number: int):
    if number < 0:
        raise HTTPException(
            status_code=400,
            detail="Factorial is not defined for negative numbers"
        )

    factorial = 1

    for i in range(1, number + 1):
        factorial = factorial * i

    return {
        "number": number,
        "factorial": factorial
    }


# 15. Find Largest of Three Numbers
@app.get("/largest")
def find_largest(number1: int, number2: int, number3: int):
    largest = max(number1, number2, number3)

    return {
        "number1": number1,
        "number2": number2,
        "number3": number3,
        "largest": largest
    }
