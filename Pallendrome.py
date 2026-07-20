word = input("Enter a word: ")
i = 0
j = len(word) - 1
while i < j:
    if word[i] != word[j]:
        print("It's not a palindrome.")
        exit()
    i += 1
    j -= 1
print("It's a palindrome!")
