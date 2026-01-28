from pathlib import Path

def readfileandfolder():
    path = Path('') # Current working directory
    items = list(path.rglob('*'))
    #rglob: This stands for Recursive Glob. It searches the current directory and goes into every subdirectory inside it.
    for i, items in enumerate(items):
        print(f"{i+1}: {items}")

def createfile():
    try:
     readfileandfolder()
     name = input("Enter the file name to create: ")
     path = Path(name)
     if not path.exists():
      with open( path , "w") as fs:
         data = input("Enter the data to write in the file: ")  
         fs.write(data)
      print("File created successfully.")
     else:
         print("File already exists.")   
    
    except Exception as e:
        print(f"An error occurred: {e}")

def readfile():
     try:         
        readfileandfolder()
        name= input("Enter the file name : ")
        fullpath = Path(name)

        with open (fullpath, "r") as fs:
          data = fs.read()
          print("File content:")
          print(data)

     except Exception as e:
         print(f"An error occurred: {e}")

def updatefile():
     try:
       readfile()
       name = input("Enter the file name to update: ")
       path= Path(name)
       with open(path , "a+") as fs:
          data = input("Enter the data to append in the file: ")  
          fs.write(data)
       print("File updated successfully.")

     except Exception as e:
       print(f"An error occurred: {e}")

def deletefile():
   try:
    readfileandfolder()
    name= input("Enter the file name to delete: ")
    path =  Path(name)
    if path.exists() and path.is_file():
       path.unlink()
       print("File deleted successfully.")
    else:
         print("File does not exist.")  
   except Exception as e:
         print(f"An error occurred: {e}")   


print("press 1 for creating a file")
print("press 2 for reading a file")
print("press 3 for updating a file")
print("press 4 for deleting a file")

choice = int(input("Enter your choice: "))
if(choice is 1):
    createfile()
elif(choice is 2):
    readfile()
elif(choice is 3):
    updatefile()   
elif(choice is 4):  
    deletefile()


