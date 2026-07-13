#!/usr/local/bin/python3
#command to run the file: python3 ./string_interview.py

#The above question is not that direct there are two possibilities
#One, if say 
String1 = ["Odisha", "Kerela"]
#and we create another string
String2 =  String1
#In this case 
print(String1 == String2) #=> True
print(String1 is String2) #=> True

#Second, if 
String3 = ["Odisha", "Kerela"]
String4 = ["Odisha", "Kerela"]
print(String3 == String4 ) #=> True
print(String3 is String4 ) #=> False



#Q2: To check the presence of a substring in a string we can use the “in” operator. If a substring is present in the string the operator will return True otherwise False.
#say
String1 = "Welcome to python string interview questions example by Jeevan Gupta"
print("Jeevan" in String1) #=> True
print("world" in String1) #=> False


#In the same way you can get the index using find() or index() method.
print('Welcome to python string interview questions example by Jeevan Gupta'.find('string')) #=> 19
print('Welcome to python string interview questions example by Jeevan Gupta'.find('list')) #=> -1
#OR
print('Welcome to python string interview questions example by Jeevan Gupta'.index('string')) #=> 19
#print('Welcome to python string interview questions example by Jeevan Gupta'.index('dictionary')) #=> ValueError: substring not found

print("\n")
#3. Can you determine if a given string’s each word starts with a capital charter and the number of words a string has?
#Ans: By using inbuilt method istitle()
print( 'Python String Interview'.istitle() ) #=> True
print( 'Python string'.istitle() ) #=> False
print( 'python string'.istitle() ) #=> False


#6. How to reverse a string?
#Ans: There is no direct funtion to reveres a string in python. but the easist way is to use slcing with negative indexing.
String1 = "python string"
print(String1[::-1])

# there is a funtion reversed() which will return reverse version of string as reversed object.

String2 = ''.join(reversed(String1))
print(String2)

print("\n")
#7. How to remove whitespace from both or specific ends of a string?
#Ans: we can use strip(), lstrip() and rstrip() methods to remove the whitespace from the desired position of the given string.
string = '  string of whitespace    '
print(string.lstrip()) #=> 'string of whitespace    '
print(string.rstrip()) #=> '  string of whitespace'
print(string.strip()) #=> 'string of whitespace'



print("\n")
#9. Is a string mutable or immutable in python? Can you prove it?
#Ans: A string is mutable, when we modify a python string that string creates a whole new object in memory space i.e. a new memory space id gets associated with the object.
#The id can be checked using the id() function.
String1 = 'python string'
print(id(String1)) #=> 140414882048752

String1 = 'python string' + 'tutorial'
print(id(String1))#=> 140414882299296

#10. How can you account for the number of times a word is appearing in a string?
#Ans: We can use the count() inbuilt method to find the number of occurrences of substring in string.
Strin1 = "python string tutorial with interview questiuon on python string"
print(Strin1.count('string'))
