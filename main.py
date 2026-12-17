#1. Convert all characters in a string to uppercase
s = input("Enter a string: ")
print(s.upper())

#2. Count the number of consonants in a string
s = input("Enter a string: ")
vowels = "aeiouAEIOU"
consonants = 0
for ch in s:
    if ch.isalpha() and ch not in vowels:
        consonants += 1
print("Consonants =", consonants)

#3. Count the number of vowels in a given string
s = input("Enter a string: ")
vowels = "aeiouAEIOU"
vowel_count = 0
for ch in s:
    if ch in vowels:
        vowel_count += 1
print("Vowels =", vowel_count)

#4. Count the number of words in a string
s = input("Enter a string: ")
words = s.split()
print("Words =", len(words))

#5. Identify the first non-repeating character in a string
s = input("Enter a string: ")
for ch in s:
    if s.count(ch) == 1:
        print(ch)
        break
else:
    print("None")

#6. Remove all digits from a string
s = input("Enter a string: ")
result = ""
for ch in s:
    if not ch.isdigit():
        result += ch
print(result)

#7. Replace all spaces in a string with underscores
s = input("Enter a string: ")
print(s.replace(" ", "_"))

#8. Reverse a string
s = input("Enter a string: ")
print(s[::-1])

#9. Determine if a string is a palindrome
s = input("Enter a string: ")
if s == s[::-1]:
    print("Palindrome")
else:
    print("Not a Palindrome")

#10. Find the longest word in a string
s = input("Enter a string: ")
words = s.split()
longest = ""
for word in words:
    if len(word) > len(longest):
        longest = word
print(longest)

#11. Convert a sentence into Title Case
s = input("Enter a sentence: ")
words = s.split()
title_words = []
for word in words:
    title_words.append(word.capitalize())
print(" ".join(title_words))

#12. Evaluate a simple arithmetic expression (+, -, *, /)
expr = input("Enter expression (e.g. 45 + 3): ")
parts = expr.split()
a = float(parts[0])
op = parts[1]
b = float(parts[2])

if op == "+":
    ans = a + b
elif op == "-":
    ans = a - b
elif op == "*":
    ans = a * b
elif op == "/":
    ans = a / b

if ans.is_integer():
    print(int(ans))
else:
    print(ans)