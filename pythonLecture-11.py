=>>> Lecture-11 || 26 November 

# 1. open 2 files
# 2. locate them, source and target
# 3. read source
# 4. write into target
# 5. close both

source = None
target = None

try:
    source = open("./souce/source.txt", "r")
    target = open("./source/copyContent.txt", "w")

    data = source.read()
    target.write(data)

except FileNotFoundError:
    print("Error: Source file or folder not found.")

finally:
    if source:
        source.close()
    if target:
        target.close()

----------------------------------------------------------------------
try:
# return object, stored in variable
    # file = open("./source/create.txt", "x")
    file = open("./source/create.txt", "r")
# read data and stored into a new variable
    # data = file.write("Test file")
    data = file.read()
# print data from the file
    print(data)
# we need to close file
    file.close()
# error resolver --> try & catch --> gracefully error handle
except FileNotFoundError:
    print("The file does not created!")


---------------------------------------------------------
# Lecture-11 --> File Operation 

# --------------test check-----------
# print("Hellow World!")

# 1. search/find file location
# ------>> file path: 
# a. relative file path
# b. Absolute file path
# c. file modes: -->> for Read a file :"r" | for write a file: "w" | 
# "a" --> append --> for update existing data file
# "x" --> create 
# "r+" --> read & write
# "rb", "wb" 

# 2. Select & Open file
# 3. Read/write file
# 4. close file 

try:
# return object, stored in variable
    file = open("./source/source.txt", "r")
# read data and stored into a new variable
    data = file.read()
# print data from the file
    print(data)
# we need to close file
    file.close()
# error resolver --> try & catch --> gracefully error handle
except FileNotFoundError:
    print("The file does not exist!")