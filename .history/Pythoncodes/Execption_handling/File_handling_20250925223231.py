# File Handling 
# Writing data in text file
# open() -to open file

# Writing to the file
with open(r"C:\Users\ko17z34\OneDrive - Kohler Co\Desktop\Selenium\Pythoncodes\Day1\new.txt", 'w') as file:
    file.write("Hello Roshan\n")
    file.write("Hello Rushi\n")
    file.write("Hello bhai\n")

# Reading from the file
with open(r"C:\Users\ko17z34\OneDrive - Kohler Co\Desktop\Selenium\Pythoncodes\Day1\new.txt", 'r') as file:
    print(file.read())         # Reads the entire content
    print(file.readline())     # This will not work as expected after file.read() since the pointer is at the end


# append data in text file 
with open(r"C:\Users\ko17z34\OneDrive - Kohler Co\Desktop\Selenium\Pythoncodes\Day1\new.txt", 'w') as file:
    file.write("Hello Asutosh")
    file.write("Hello bhau")

file.close()    