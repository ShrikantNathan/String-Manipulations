from collections import abc
from random import choice
from typing import Any, MutableSequence, Iterable, Union
import math
import re


def string_reverser_for_different_usecases(user_case_input: Union[Union[int, Iterable[int]], Union[str, MutableSequence[str]]]) -> Any:
    if isinstance(user_case_input, str):
        return colorama.Fore.BLUE + ''.join(list(reversed(user_case_input)))
    elif isinstance(user_case_input, list):
        return list(map(lambda x: ''.join(list(reversed(x))), user_case_input))
    elif isinstance(user_case_input, float):
        user_case_input = int(user_case_input)
        return float(str(user_case_input)[::-1])
    else:
        print('Invalid input')


def string_reverser_new(user_string: Union[Union[str, int], Any]):
    try:
        if isinstance(user_string, str):
            if user_string.__contains__("."):   # Handler that checks if the string contains floating point values
                temp = int(user_string.split(".")[0])
                return float("".join(list(reversed(str(temp)))))
            return ''.join(list(reversed(user_string)))
        elif isinstance(user_string, int):
            return int(''.join(list(reversed(str(user_string)))))
        elif isinstance(user_string, float):
            return float(''.join(list(reversed(str(int(user_string))))))
    except Exception as e:
        print("Error occured while parsing:", e)
        return


def number_reverser_special_edition(num_input: Union[Union[int, float]]):
    """Performs robust number reversal algorithm on a number or a set of numbers.
    It even preprocesses string prior to passing on in number reverser algorithm.

    Args:
        num_input (Union[Union[int, float]]): the number or a list of numbers to which this algorithm will be applied
    """
    def contains_special_chars(user_str: str):
        """Checks up for special character occurences inside a string.

        Args:
            user_str (str): string to which this operation is tested for.

        Returns:
            _type_: bool.
        """
        valid_number_pattern = r'^[+-]?\d+(\.\d+)?$'
        return not bool(re.fullmatch(valid_number_pattern, user_str.strip()))

    try:
        if isinstance(num_input, int):
            return int("".join(list(reversed(str(num_input)))))
        elif isinstance(num_input, float):
            return float("".join(list(reversed(str(int(num_input))))))
        elif isinstance(num_input, str):
            if contains_special_chars(num_input):
                nos_only = [num_let for num_let in tuple(num_input) if not contains_special_chars(num_let)]
                if str(num_input).__contains__("."):
                    nos_only = [num_let for num_let in list(num_input)[:list(num_input).index(".")] if not contains_special_chars(num_let)]
                    return float("".join(list(reversed(str(int("".join(nos_only)))))))
                return int("".join(list(reversed("".join(nos_only)))))
        elif isinstance(num_input, (list, tuple, set)):
            return [number_reverser_special_edition(term) for term in num_input]
    except Exception as e:
        print("Exception occured:", e)
        return


# print(string_reverser_new("12345.12"))
print(number_reverser_special_edition(["Shrikant123*", 1234.0, float(255), "5678"]))
# print(string_reverser_for_different_usecases('shrikant'))
# print(string_reverser_for_different_usecases(['shrikant', 'ronak', 'aditya', 'tejas']) + colorama.Fore.BLUE)
# print(string_reverser_for_different_usecases([round(random.uniform(10, 50), 2) for i in range(20)]))