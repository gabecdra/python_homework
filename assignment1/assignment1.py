# Task 1: Hello
def hello():
    return "Hello!"

print(hello())

# Task 2: Greeting
def greet(name):
    return f"Hello, {name}!"

print(greet("Bartholemew"))

# Task 3: Calculator
def calc(a, b, operation="multiply"):
    try:
        if operation == "add":
            return a + b
        elif operation == "subtract":
            return a - b
        elif operation == "multiply":
            return a * b
        elif operation == "divide":
            return a / b
        elif operation == "modulo":
            return a % b
        elif operation == "int_divide":
            return a // b
        elif operation == "power":
            return a ** b
        else:
            return "Invalid operation"
    except ZeroDivisionError:
        return "You can't divide by 0!"
    except TypeError:
        return "You can't multiply those values!"
    
# Task 4: Data Type Conversion
def data_type_conversion(value, dtype):
    try:
        if dtype == "float":
            return float(value)
        elif dtype == "str":
            return str(value)
        elif dtype == "int":
            return int(value)
        else:
            return f"Invalid data type requested: {dtype}"
    except ValueError:
        return f"You can't convert {value} into a {dtype}."
    
# Task 5: Grading System
def grade(*args):
    try:
        average = sum(args) / len(args)
        
        if average >= 90:
            return "A"
        elif average >= 80:
            return "B"
        elif average >= 70:
            return "C"
        elif average >= 60:
            return "D"
        else:
            return "F"
    except (TypeError, ZeroDivisionError):
        return "Invalid data was provided."
    
# Task 6: Use a For Loop with a Range
def repeat(string, count):
    result = ""
    for i in range(count):
        result += string
    return result

# Task 7: Student Scores
def student_scores(statistic, **kwargs):
    if statistic == "best":
        best_student = max(kwargs, key=kwargs.get)
        return best_student
    elif statistic == "mean":
        scores = kwargs.values()
        return sum(scores) / len(scores)
    
# Task 8: Titleize
def titleize(title):
    little_words = {"a", "on", "an", "the", "of", "and", "is", "in"}
    words = title.split()
    
    for i, word in enumerate(words):
        if i == 0 or i == len(words) - 1:
            words[i] = word.capitalize()
        elif word.lower() not in little_words:
            words[i] = word.capitalize()
        else:
            words[i] = word.lower()
    
    return " ".join(words)

# Task 9: Hangman
def hangman(secret, guess):
    result = ""
    for letter in secret:
        if letter in guess:
            result += letter
        else:
            result += "_"
    return result

# Task 10: Pig Latin (alternative version)
def pig_latin(sentence):
    vowels = "aeiou"
    words = sentence.split()
    result = []
    
    for word in words:
        if "qu" in word:
            pos = word.index("qu")
            pig_word = word[pos + 2:] + word[:pos] + "quay"
        elif word[0] in vowels:
            pig_word = word + "ay"
        else:
            for i, letter in enumerate(word):
                if letter in vowels:
                    pig_word = word[i:] + word[:i] + "ay"
                    break
            else:
                pig_word = word + "ay"
        
        result.append(pig_word)
    
    return " ".join(result)