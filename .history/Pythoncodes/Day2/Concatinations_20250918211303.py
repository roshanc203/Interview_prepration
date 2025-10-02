# Concatinations in Python
str1 = "Hello"
str2 = "World"
# Using + operator
result1 = str1 + " " + str2
print("Using + operator:", result1)
# Using join() method
result2 = " ".join([str1, str2])
print("Using join() method:", result2)
# Using f-strings (Python 3.6+)
result3 = f"{str1} {str2}"
print("Using f-strings:", result3)
# Using % operator
result4 = "%s %s" % (str1, str2)
print("Using % operator:", result4)
# Using format() method
result5 = "{} {}".format(str1, str2)
print("Using format() method:", result5)
