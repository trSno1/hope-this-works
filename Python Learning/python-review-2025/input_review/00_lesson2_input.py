# Goal: show how input works, type conversion, and basic math output.


print("Welcome! We'll do some math.")
#input function always returns to string
#input function allows us to prompt the user for information
name= input("What's your name?")
print(f"Hello, {name}!")
# Get two numbers from the user and ask for their name to personalize the experience
birthday = input ("When is your birthday(09/28)" )
print (f"Awesome!I'll remember that your birthday is on {birthday}. ")

num1 = int(input("Enter the first number: "))
Num2 = int(input("Enter the second number: "))

print(f"Great, {name}! You entered {num1}and {Num2}")
print(num1 + Num2 )
print ( num1 + Num2)












# Student  notes (say out loud):

        # “input() is always text. That’s why we convert.”

        # “float() lets us do decimal math; int() is only whole numbers.”

        # “Division by zero crashes programs—so we check first.”

        # “{value:.2f} rounds to 2 decimals right in the f-string.”

# Common pitfalls to point out:

        # Forgetting to cast → "3" + "4" becomes "34" (string concatenation)

        # Using ^ for exponent (Python uses **)

        # Missing quotes around string literals

        # Forgetting the f in f-strings