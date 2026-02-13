# import os
# with open("filemanipulation.txt", "a") as f:
#     f.write("hello, this is txt file\n hello")

# with open("filemanipulation.txt", "r") as f:
#     lines= f.readlines()
#     print(lines)
# # os.remove("filemanipulation.txt")
# if lines:
#     lines= lines[:-1]

# with open("filemanipulation.txt", "w") as f:
#     f.writelines(lines)

# with open("filemanipulation.txt", "a") as f:
#     f.write("another text")
# with open("filemanipulation.txt","r") as f:
#     print(f.readlines())   


with open("filemanipulation.txt", "a") as f:
    f.write("this is a text file \n hello")

with open("filemanipulation.txt","r") as f:
    lines= f.readlines()
    print(lines)

if lines:
    lines= lines[:-1]

with open("filemanipulation.txt", "w") as f:
    f.writelines(lines)
with open("filemanipulation.txt", "a") as f:
    f.write("other text appended")
with open("filemanipulation.txt", "r")  as f:
    print(f.readlines())