
with open("file.txt", "r") as f:
    text = f.read()

print("Count of a:", text.count("a"))
print("Count of e:", text.count("e"))
print("Count of i:", text.count("i"))
print("Count of o:", text.count("o"))
print("Count of u:", text.count("u"))

with open("file.txt", "r") as f:
    counter = 0
    for i in f:
        counter += 1
    print("Number of lines:", counter)

with open("file.txt", "w") as f:
    f.writelines("this is file management lesson1\nthis is saloni\n i live in pune \nhellow world")

with open("file.txt", "r") as f:
    lines = f.readlines()

    print("2nd line:", lines[1])
    print("4th line:", lines[3])

with open("file.txt", "r") as f:
    words = f.read().split()

print("Total words:", len(words))
print("Unique words:", set(words))


