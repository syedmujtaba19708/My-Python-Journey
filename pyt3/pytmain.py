#Strings in python:
a = "Mujtaba" #This is a string known as a sequence of characters

#to check length of a string we use len function
print(len(a))

b = 'Mujtaba' #This is a string known as a sequence of characters
c = '''Mujtaba''' #This is a string known as a sequence of characters
#strings are not changeable in python
 #accessing indexes of string
nameshort1=a[3] 
nameshort2=b[2]
nameshort3=c[1]
#string slicing
nameshortfinal=a[0:3] #first one is included last one is not included

#negatice slicing is different than normal slicing
name="user19708"
print(name[-4:-1])
#another way to do this is convert negative indexes to positive

print(name[:4]) #this means 0:
print(name[4:]) #this means 4:-1

#using skipping in slicing
num = "01234 56789"
print(num[1:7:3])

#functions in strings

print(len("gjhbvjsdfhvhfe")) #this will return the length of given string

mystring="mystring"
mystring.endswith("g") #checks if the string ends with "g"

string2="abracadabra"
count= string.count("c") #checks the number of times 'c' has been scanned in string2

s="hello"
capitalized_s= s.capitalize() #capitalizes the first letter of any string
print(capitalized_s)

upper_s=s.upper() #converts whole string to upper case
print(upper_s)

lower_s=upper_s.lower() #converts a whole string to lower case
print(lower_s)

s2="hello world"
title_s2=s2.title() #capitalizes the first letter of every word in the string
print(title_s2)
