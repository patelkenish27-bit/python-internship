def count_vowels(string):
    vowels = "aeiouAEIOU"
    count = 0
    for char in string:
        if char in vowels:
            count += 1
    return count
print("Enter a string: ")
string = input()
vowel_count = count_vowels(string)
print("Number of vowels in the string:", vowel_count)
