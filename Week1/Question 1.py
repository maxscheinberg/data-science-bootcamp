def num_vowels(word):
    vowels = ['a','e','i','o','u']
    sum = 0
    for char in word.lower():
        if char in vowels:
            sum += 1
    return sum