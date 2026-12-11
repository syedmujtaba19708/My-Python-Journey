''' 
This is an exercise to practice what we learned in pytmain of pyt3 strings
following questions will be solved:

1. Write a python program to display a user entered name followed by Good
Afternoon using input () function.

2. Write a program to fill in a letter template given below with name and date.
letter = 
Dear <|Name|>,
You are selected!
<|Date|>

3. Write a program to detect double space in a string.

4. Replace the double space from problem 3 with single spaces.

5. Write a program to format the following letter using escape sequence
characters.
letter = "Dear Harry, this python course is nice. Thanks!"
'''
# Write a python program to display a user entered name followed by Good
Afternoon using input () function.

print("Enter your name: ")
name=input()
print("Good Afternoon, ", name)

# Write a program to fill in a letter template given below with name and date.
letter = 
Dear <|Name|>,
You are selected!
<|Date|>

print("Enter selected person name: ")
name=input()
print("Enter date: ")
date=input()
print("Dear ", name,"\n You are selected \n", date)

# Write a program to detect double space in a string.
string1=input("Enter a string:")
string1_count=string1.count("  ")
print(string1_count, " double spaces")

# Replace the double space from problem 3 with single spaces.
string1=input("Enter a string:")
string1_count=string1.count(" ")
print(string1_count, " spaces")

# Write a program to format the following letter using escape sequence
characters.
letter = "Dear Harry, this python course is nice. Thanks!"
letter_formatted = "Dear Harry,\n This python course is nice.\n Thanks!"