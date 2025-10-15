# 23/09/2025 Corey Schafer - Python Tutorial for Beginners 2: Working with Textual Data
# Working with single and double quotes
message = 'Hello World'

print(message)

message2 = "Ian's World"

print(message2)

message3 = """Ian's World was a good cartoon in the 1900s"""

print(len(message3))

message4 = """"Ian's World was a good cartoon in the 1900s"""

print(message4[7])

# Slicing
print(message4[7:12]) # includes 7, excludes 12
print(message4[:12]) # starts at beginning, excludes 12
print(message4[7:]) # includes 7, goes to end

message5 = 'Hello World'

print(message5)

print(message5.upper()) # makes all letters uppercase
print(message5.lower()) # makes all letters lowercase
print(message5.title()) # makes first letter of each word uppercase

print(message5.count('o')) # counts how many times 'o' appears in the string
print(message5.find('o')) # finds the first index of 'o' in the string

message5.replace('World', 'Universe') # replaces 'World' with 'Universe'

new_message5 = message5.replace('World', 'Universe') # replaces 'World' with 'Universe'
print(new_message5) 

greeting = 'Hello'
name = 'Ian'

# Concatenation
message6 = greeting + name
print(message6)

message7 = greeting + ', ' + name + '!'
print(message7) 

# Formatted string (f-string)
message8  = '{}, {}. Welcome!'.format(greeting, name)
print(message8) 

message9 = f'{greeting}, {name}. Welcome!'
print(message9) 

# 
print(dir(name)) # shows all attributes and methods for the object
# print(help(str)) # shows all attributes and methods for the str class
print(help(str.lower)) # shows how to use the lower method
