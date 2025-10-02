# File Handling 
# Writing data in text file
# open() -to open file

# File Handling - Writing data to a text file

# Open the file in write mode
file = open(r"C:\Users\ko17z34\OneDrive - Kohler Co\Desktop\Selenium\Pythoncodes\Exception_handling\new.txt", 'w')

# Write data to the file
file.write("Hello Roshan\n")
file.write("Hello Rushi\n")
file.write("Hello bhai\n")

# Close the file
file.close()