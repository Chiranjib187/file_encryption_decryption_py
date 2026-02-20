def encryption(filename,key):
    file = open(filename, "r")
    data = file.read()
    file.close()

    encryp = " "
    for char in data:
        encryp += chr((ord(char)+key)%256)

    file = open("myfile.txt", "w")
    file.write(encryp)
    file.close()
    print("Encryption successfull !!")

def decryption(filename,key):
    file = open(filename, "r")
    data = file.read()
    file.close()

    decryp = " "
    for char in data:
        encryp += chr((ord(char)-key)%256)

    file = open("myfile.txt", "w")
    file.write(decryp)
    file.close()
    print("Decryption successfull !!")

print("1. For encryption")
print("2. For decryption")

choice = int(input("Enter your choice from 1/2):"))
key = int(input("Enter your key: "))

if choice == 1:
    encryption("myfile.txt",key)
elif choice == 2:
    decryption("myfile.txt",key)
else:
    print("invalid choice!!")


