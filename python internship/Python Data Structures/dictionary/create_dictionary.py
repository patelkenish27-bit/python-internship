python_marks={
    "kenish": 90,
    "aksh": 85,
    "meet": 78,
    "mann": 92,
    "krish": 86,
    }
print("\n The student marks dictionary is:", python_marks)

python_marks["daksh"] = 77
print("\n The updated student marks dictionary is:", python_marks)

del python_marks["meet"]
print("\n The student marks dictionary after deleting Meet is:", python_marks)


cppm_marks={
    "jay": 88,
    "astha": 95,
    "archi": 89,
}
print("\n The C++ marks dictionary is:", cppm_marks)


print("\n The merged student marks dictionary is:", {**python_marks, **cppm_marks})

if "krish" in python_marks:
    print("\n Krish's marks are:", python_marks["krish"])

text = "hello , i am kenish and i am learning python programming language"
word_freq = {}
for word in text.split():
    word_freq[word] = word_freq.get(word, 0) + 1
print("\n The word frequency dictionary is:", word_freq)

print("\n The student with the highest marks is:", max(python_marks, key=python_marks.get), "with", python_marks[max(python_marks, key=python_marks.get)], "marks")

print("\n The reversed student marks dictionary is:", {value: key for key, value in python_marks.items()})

print("\n The updated student marks dictionary is:", {**python_marks, "krish": 90})

print("\n The converted dictionary is:", dict([("kenish", 90), ("astha", 95), ("archi", 89)]))