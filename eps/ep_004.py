#lists tuples and sets
courses = ['History', 'Math', 'Physics', 'CompSci']

print(courses) # prints the whole list of courses

print(len(courses)) # prints the lenght of the list

print(courses[1]) # prints the second item in the list (note that indexing starts at 0)

print(courses[-1]) # prints the last item in the list

print(courses[0:2]) # prints from index 0 to index 2 (not including index 2)

print(courses[1:3]) # prints from index 1 to the end of the list

print(courses[2:]) # prints from index 2 to the end of the list

courses.append('Art') # adds 'Art' to the end of the list

print(courses)

courses.insert(0, 'Biology') # adds 'Biology' to the start of the list

print(courses)

courses_2 = ['Education', 'Health']

courses.extend(courses_2) # adds the items in courses_2 to the end of courses

print(courses)

courses.remove('Math') # removes 'Math' from the list

print(courses)

popped = courses.pop(3) # removes the last item from the list and returns it

print(popped)