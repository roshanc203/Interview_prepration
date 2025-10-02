# File Handling 
# Writing data in text file
# open() -to open file

# Using raw string and correct mode
with open(r"C:\Users\ko17z34\OneDrive - Kohler Co\Desktop\Selenium\Pythoncodes\Day1\new.txt", 'w') as file:
    file.write("Hello Roshan\n")
    file.write("Hello Rushi\n")
    file.write("Hello bhai\n")

with open("C:\Users\ko17z34\OneDrive - Kohler Co\Desktop\Selenium\Pythoncodes\Day1\new.txt", 'r') as file:
    print(file.read())
    print(file.readline)