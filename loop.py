word = input("Enter a word: ")
letter = input("Enter a letter to count: ")

count = 0

for ch in word:
    if ch == letter:
        count += 1

print("The letter appears", count, "times")
