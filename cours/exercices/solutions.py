"""
Solutions des exercices
=======================

Lancer : python3 solutions.py
"""

import sys

from exercices import run_checks


def rectangle_perimeter(width, height):
    return 2 * (width + height)


def price_incl_tax(price_excl_tax):
    return round(price_excl_tax * 1.20, 2)


def initials(first_name, last_name):
    return f"{first_name[0].upper()}.{last_name[0].upper()}."


def is_palindrome(word):
    word = word.lower()
    return word == word[::-1]


def ticket_price(age):
    if age < 12:
        return 5
    if age >= 65:
        return 7
    return 10


def sum_up_to(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total


def count_vowels(text):
    count = 0
    for letter in text.lower():
        if letter in "aeiouy":
            count += 1
    return count


def only_positive(numbers):
    return [n for n in numbers if n > 0]


def second_largest(numbers):
    unique_sorted = sorted(set(numbers), reverse=True)
    return unique_sorted[1]


def cart_total(cart, prices):
    total = 0
    for product, quantity in cart.items():
        total += quantity * prices[product]
    return round(total, 2)


def best_student(grades):
    best_name = None
    best_grade = -1
    for name, grade in grades.items():
        if grade > best_grade:
            best_name = name
            best_grade = grade
    return best_name
    # Version courte : return max(grades, key=grades.get)


def format_usernames(full_names):
    usernames = []
    times_used = {}  # identifiant de base -> nombre de fois déjà attribué
    for full_name in full_names:
        words = full_name.lower().split()
        base = f"{words[0][0]}.{words[-1]}"
        times_used[base] = times_used.get(base, 0) + 1
        if times_used[base] == 1:
            usernames.append(base)
        else:
            usernames.append(f"{base}{times_used[base]}")
    return usernames


if __name__ == "__main__":
    run_checks(sys.modules[__name__])
