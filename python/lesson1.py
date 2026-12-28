def count_letter(word, target):
    count = 0
    for letter in word:
        if letter == target:
            count = count + 1
    return count
print(count_letter("ahmed", "m"))
print(count_letter("pakistan", "a"))
print(count_letter("coder", "e"))
print(count_letter("student", "t"))

