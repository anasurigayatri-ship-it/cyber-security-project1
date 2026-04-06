text = input("Enter something: ")

file = open("output.txt", "w")
file.write(text)
file.close()

print("Data saved successfully")
