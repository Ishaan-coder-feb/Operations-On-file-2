import os
with open("Science-notes.txt","w") as f:
    f.write("Planets Orbit the Sun. \n")
    f.write("The Moon causes Tides. \n")
    f.write("Light is faster than sound. \n")
    f.write("Plants convert sunlight into food \n")
with open("Math-notes.txt","w") as f:
    f.write(" Triangles have 3 sides. \n")
    f.write(" Pi is 3.14. \n")
    f.write(" Area of a rectangle= length * width. \n")
    f.write(" Prime numbers only divide by 1 and themselves. \n")
with open("Science-notes.txt","r") as f:
    science=f.read()
    print("Science Notes---: \n",science)
with open("Math-notes.txt") as f:
    for line in f:
        words=line.split()
        print(len(words),"words =>", line.strip())
if os.path.exists("CombinedNotes-file.txt"):
    print("The file exists--deleting now")
    os.remove("CombinedNotes-file.txt")
else:
    print("The file does not esist--creating now!")
content=""
with open("Science-notes.txt","r") as f:
    content+="--Science Notes--"
    content+= f.read() + "\n"
with open("Math-notes.txt","r") as f:
    content+="--Math Notes--"
    content+= f.read() + "\n"    
with open ("Output-file.txt","w") as f:
    f.write(content)
with open ("Output-file.txt","r") as f:    
    output=f.read()
    print(output)
