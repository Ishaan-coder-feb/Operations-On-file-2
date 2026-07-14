import os
with open ("Science-notes.txt","w") as f:
    f.write(" Planets Orbit the Sun. \n")
    f.write("The Moon causes Tides. \n")
    f.write(" Light is faster than sound. \n")
    f.write(" Plants convert sunlight into food \n")
with open ("Science-notes.txt","r") as f:
    science=f.read()
    print(science)
with open("Math-notes.txt","w") as f:
    f.write(" Triangles have 3 sides. \n")
    f.write(" Pi is 3.14. \n")
    f.write(" Area of a rectangle= length * width. \n")
    f.write(" Prime numbers only divide by 1 and themselves. \n")
with open("Math-notes.txt","r") as f:
    for line in f:
        words=line.split()
        print(len(words), "Words =>", line.strip())
    if os.path.exists("All-notes.txt"):
         print("The file exists!Deleting---")
         os.remove("All-notes.txt") 
    else:
        print("The file does not exist-creating now---")
    
content=""
with open('Science-notes.txt', 'r') as f:
    content += "Science-notes.txt: \n"
    content+= f.read() +"\n"
with open ("Math-notes.txt","r") as f:
    content+= "Math-notes.txt: \n"
    content+=f.read() + "\n"
    
with open("All-notes.txt","w") as g:
        g.write(content)
        print("All notes have been saved to this file")
with open("All-notes.txt","r") as g:
    notes=g.read()
    print("The final combined notes are: \n",notes)
             
