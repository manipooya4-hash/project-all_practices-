file = open("text.txt", "r")

text = file.read().lower()

file.close()

letters = {}

for char in text:

    if char.isalpha():

        if char in letters:
            letters[char] += 1

        else:
            letters[char] = 1

file2 = open("result.txt", "w")

for char in sorted(letters, reverse=True):

    file2.write(char + " : " + str(letters[char]) + "\n")

file2.close()
print(letters)
print('done')