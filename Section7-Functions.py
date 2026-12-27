# -*- coding: utf-8 -*-
"""
Created on Tue Dec 13 12:45:46 2022
How to do data analysis with Python programming

@author: https://www.youtube.com/@easydatascience2508
"""

##Section 7. Functions

##Lecture 1. Defining a function
#Defining a simple Function
def greet_user():
    """Display a simple greeting."""
    print("Hello!")

greet_user()


#Passing Information to a Function
def greet_user(username):
    """Display a simple greeting."""
    print("Hello, " + username.title() + "!")
    
greet_user('jesse')














##Lecture 2.  Passing arguments to function
#Example of pets type and its name
def describe_pet(animal_type, pet_name):
    """Display information about a pet."""
    print("\nI have a " + animal_type + ".")
    print("My " + animal_type + "'s name is " + pet_name.title() + ".")

#Positional Arguments
describe_pet('hamster', 'harry')
describe_pet('dog', 'willie')

#Keyword Arguments
describe_pet(animal_type='hamster', pet_name='harry')
describe_pet(pet_name='harry', animal_type='hamster')


#Default Values
def describe_pet(pet_name, animal_type='dog'):
    """Display information about a pet."""
    print("\nI have a " + animal_type + ".")
    print("My " + animal_type + "'s name is " + pet_name.title() + ".")
    
# A dog named Willie.
describe_pet('willie')
describe_pet(pet_name='willie')


# Equivalent calls
# A dog named Willie.
describe_pet('willie')
describe_pet(pet_name='willie')

#A hamster named Harry
describe_pet('harry', 'hamster')
describe_pet(pet_name='harry', animal_type='hamster')
describe_pet(animal_type='hamster', pet_name='harry')












##Lecture 3. Functions: Returning a Simple Value
#a function that takes a first and last name, and returns 
#a neatly formatted full name
def get_formatted_name(first_name, last_name):
    """Return a full name, neatly formatted."""
    full_name = first_name + ' ' + last_name
    return full_name.title()
    
musician = get_formatted_name('jimi', 'hendrix')
print(musician)


#Making an Argument Optional
#A first attempt to include middle names might look like this:
def get_formatted_name(first_name, middle_name, last_name):
    """Return a full name, neatly formatted."""
    full_name = first_name + ' ' +  middle_name + ' ' + last_name
    return full_name.title()
    
musician = get_formatted_name('john', 'hooker', 'lee')
print(musician)



#A better solution is to to make the middle name optional. 
#We can give the middle_name argument an empty default value 
#and ignore the argument unless the user provides a value:
def get_formatted_name(first_name, last_name, middle_name=''):
    """Return a full name, neatly formatted."""
    if middle_name:
        full_name = first_name + ' ' +  middle_name + ' ' + last_name
    else:
        full_name = first_name + ' ' + last_name
    return full_name.title()
    
musician = get_formatted_name('jimi', 'hendrix')
print(musician)

musician = get_formatted_name('john', 'hooker', 'lee')
print(musician)















##Lecture 4. Functions: Return a Dictionary
#returns a dictionary representing a person
def build_person(first_name, last_name):
    """Return a dictionary of information about a person."""
    person = {'first': first_name, 'last': last_name}
    return person

musician = build_person('jimi', 'hendrix')
print(musician)



#Returning a Dictionary,'age' as optional
def build_person(first_name, last_name, age=''):
    """Return a dictionary of information about a person."""
    person = {'first': first_name, 'last': last_name}
    if age:
        person['age'] = age
    return person

musician = build_person('jimi', 'hendrix', age=27)
print(musician)















##Lecture 5. Using a Function with a while Loop
def get_formatted_name(first_name, last_name):
    """Return a full name, neatly formatted."""
    full_name = first_name + ' ' + last_name
    return full_name.title()

while True:
    print("\nPlease tell me your name:")
    print("(enter 'q' at any time to quit)")
    
    f_name = input("First name: ")
    if f_name == 'q':
        break
    l_name = input("Last name: ")
    if l_name == 'q':
        break
    formatted_name = get_formatted_name(f_name, l_name)
    print("\nHello, " + formatted_name + "!")
    













##Lecture 6. Passing a List to function
#Passing a List of names to a function called greet_users(),
#which greets each person in the list individually
def greet_users(names):
    """Print a simple greeting to each user in the list."""
    for name in names:
        msg = "Hello, " + name.title() + "!"
        print(msg)

usernames = ['hannah', 'ty', 'margot']
greet_users(usernames)



#Modifying a List in a Function
#does this without using functions
# Start with some designs that need to be printed.
unprinted_designs = ['iphone case', 'robot pendant', 'dodecahedron']
completed_models = []
# Simulate printing each design, until none are left.
# Move each design to completed_models after printing.
while unprinted_designs:
    current_design = unprinted_designs.pop()
    # Simulate creating a 3D print from the design.
    print("Printing model: " + current_design)
    completed_models.append(current_design)

# Display all completed models.
print("\nThe following models have been printed:")
for completed_model in completed_models:
    print(completed_model)
    

#Modifying a List in a Function, using 2 functions    
def print_models(unprinted_designs, completed_models):
    """
    Simulate printing each design, until there are none left.
    Move each design to completed_models after printing.
    """
    while unprinted_designs:
        current_design = unprinted_designs.pop()
    
        # Simulate creating a 3d print from the design.
        print("Printing model: " + current_design)
        completed_models.append(current_design)
        
def show_completed_models(completed_models):
    """Show all the models that were printed."""
    print("\nThe following models have been printed:")
    for completed_model in completed_models:
        print(completed_model)
        
        
unprinted_designs = ['iphone case', 'robot pendant', 'dodecahedron']
completed_models = []

print_models(unprinted_designs, completed_models)
show_completed_models(completed_models)
unprinted_designs  #empty now


#If you do not want to modify the original list
#You can use a copy of a list when you are calling the function
unprinted_designs = ['iphone case', 'robot pendant', 'dodecahedron']
completed_models = []

print_models(unprinted_designs[:], completed_models)
show_completed_models(completed_models)
unprinted_designs      #not modified











#Lecture 7. Passing an arbitrary number of arguments to function
#Passing an Arbitrary Number of Arguments to Function
def make_pizza(*toppings):
    """Print the list of toppings that have been requested."""
    print(toppings)
    
make_pizza('pepperoni')
make_pizza('mushrooms', 'green peppers', 'extra cheese')


#replace the print statement with a loop that runs through
#the list of toppings and describes the pizza being ordered
def make_pizza(*toppings):
    """Summarize the pizza we are about to make."""
    print("\nMaking a pizza with the following toppings:")
    for topping in toppings:
        print("- " + topping)
        
make_pizza('pepperoni')
make_pizza('mushrooms', 'green peppers', 'extra cheese')




#Mixing Positional and Arbitrary Arguments
def make_pizza(size, *toppings):
    """Summarize the pizza we are about to make."""
    print("\nMaking a " + str(size) +
          "-inch pizza with the following toppings:")
    for topping in toppings:
        print("- " + topping)
        
make_pizza(16, 'pepperoni')
make_pizza(12, 'mushrooms', 'green peppers', 'extra cheese')




#Using Arbitrary Keyword Arguments
def build_profile(first, last, **user_info):
    """Build a dictionary containing everything we know about a user."""
    profile = {}
    profile['first_name'] = first
    profile['last_name'] = last
    for key, value in user_info.items():
        profile[key] = value
    return profile

user_profile = build_profile('albert', 'einstein',
                             location='princeton',
                             field='physics')
print(user_profile)















##Lecture 8. Storing Your Functions in Modules
#Importing an Entire Module
#A module file pizza.py, saved in the same directory as this 
#source file in your computer.
import os
work_path="d:\\PythonBeginningCourse"
os.chdir(work_path)      #setting new working directory

#Now we can import the module pizza we just created and 
#then makes two calls to make_pizza():      
import pizza
pizza.make_pizza(16, 'pepperoni')
pizza.make_pizza(12, 'mushrooms', 'green peppers', 'extra cheese')



#Importing Specific Functions
from pizza import make_pizza
make_pizza(16, 'pepperoni')
make_pizza(12, "mushrooms", "green peppers", "extra cheese")


#Using as to Give a Function an Alias
from pizza import make_pizza as mp
mp(16, 'pepperoni')
mp(12, 'mushrooms', 'green peppers', 'extra cheese')


#Using as to Give a Module an Alias
import pizza as p
p.make_pizza(16, 'pepperoni')
p.make_pizza(12, 'mushrooms', 'green peppers', 'extra cheese')


#Importing All Functions in a Module
#*** just know this form if you see another code 
#best not use this form, however
from pizza import *
make_pizza(16, 'pepperoni')
make_pizza(12, 'mushrooms', 'green peppers', 'extra cheese')

















### Lecture 9. Map() function

# Return double of n
def summation(n):
    return n + n
 
# We double all numbers using map()
numbers = (1, 2, 3, 4)
result = map(summation, numbers)
print(list(result))


# Double all numbers using map and lambda
 
numbers = (1, 2, 3, 4)
result = map(lambda x: x + x, numbers)
print(list(result))



# Add two lists using map and lambda
 
numbers1 = [1, 2, 3]
numbers2 = [4, 5, 6]
 
result = map(lambda x, y: x + y, numbers1, numbers2)
print(list(result))



# List of strings
lst = ['sat', 'bat', 'cat', 'mat']
 
# map() can listify the list of strings individually
test = list(map(list, lst))
print(test)




# Define a function that doubles even numbers and leaves odd 
#numbers as is
def double_even(num):
    if num % 2 == 0:
        return num * 2
    else:
        return num
 
# Create a list of numbers to apply the function to
numbers = [1, 2, 3, 4, 5]
 
# Use map to apply the function to each element in the list
result = list(map(double_even, numbers))
 
# Print the result
print(result)  # [1, 4, 3, 8, 5]

















### Lecture 10. Lambda function

# A simple regular user-defined function, and its lambda function
#alternative

def f_square(x):
    return x**2

f_square(10)


lambda x: x**2

(lambda x: x**2)(10)

result= lambda x: x**2

result(10)


#A lambda function which contains simple conditional test.
calc = lambda num: "Odd number" if num % 2 != 0 else "Even number"
 
print(calc(20))
print(calc(19))



# Invoking lambda return value to perform various operations
concate = lambda s: ''.join([char for char in s if not char.isdigit()])
print("filter_nums():", concate("Wilson32"))
 
do_exclaim = lambda s: s + '!'
print("do_exclaim():", do_exclaim("I like programming"))
 
find_sum = lambda n: sum([int(x) for x in str(n)])
print("find_sum():", find_sum(301301))




#The lambda function gets more helpful when used inside a function.
#We can use lambda function inside map(), filter(), sorted() 
#and many other functions.

lst = ["23", "32", "56", "0", "-3", "-18"]
# sort list[str] numerically using sorted()
# and custom sorting key using lambda
print("Sorted numerically:",
      sorted(lst, key=lambda x: int(x)))
 
# filter positive even numbers
# using filter() and lambda function
print("Positive even numbers have been excluded:",
      list(filter(lambda x: not (int(x) % 2 == 0 and int(x) > 0), lst)))
 
# added 10 to each item after type and
# casting to int, then convert items to string again
print("Operation on each item using lambda and map()",
      list(map(lambda x: str(int(x) + 10), lst)))
























### Lecture 11. partial() function
from functools import partial

#example 1
  
# A normal function
def f(x1, x2, x3):
    return x1*2 + x2**2  + x3/2
  
# A partial function that calls f with
# x1 as 32, x2 as 22.
g = partial(f, 32,22)
  
# Calling g()
#Since we have pre-filled our function with some constant values
# of x1, x2. And g() just takes a single argument i.e. the variable x3.
print(g(20))



#Example 2

# A normal function
def add(x1, x2, x3):
    return 32 * x1 + 22 * x2 + x3
  
# A partial function with b = 1 and c = 2
add_part = partial(add, x3 = 20, x2 = 22)
  
# Calling partial function
#Since we have pre-filled our function with some constant values
# of x3, x2. And add_part() just takes a single argument i.e. 
#the variable x1.
print(add_part(32))










### Gather Positional Arguments with *

#When used inside the function with a parameter, an asterisk 
#groups a variable number of positional arguments into a 
#tuple of parameter values

def print_args(*args):
    print('Positional argument tuple:', args)

#If you call it with no arguments, you get nothing in *args:
print_args()


#Whatever you give it will be printed as the args tuple:
print_args(3, 2, 1, 'wait!', 'uh...')


#If your function has required positional arguments as well, 
#*args goes at the end and grabs all the rest:
def print_more(required1, required2, *args):
    print('Need this one:', required1)
    print('Need this one too:', required2)
    print('All the rest:', args)
    
    
print_more('cap', 'gloves', 'scarf', 'monocle', 'mustache wax')










### Inner Functions
#You can define a function within another function:
    
def outer(a, b):
    def inner(c, d):
        return c + d
    return inner(a, b)    

outer(4, 7)

#For a string example, this inner function adds some 
#text to its argument:
    
def knights(saying):
    def inner(quote):
        return "We are the knights who say: '%s'" % quote
    return inner(saying)

knights('Ni!')











###Closures

# inner2() uses the outer saying parameter directly instead 
#of getting it as an argument.
# knights2() returns the inner2 function name instead of 
#calling it.


def knights2(saying):
    def inner2():
        return "We are the knights who say: '%s'" % saying
    return inner2

#Let’s call knights2() twice, with different arguments:
a = knights2('Duck')
b = knights2('Hasenpfeffer')


#They’re functions, but they’re also closures:
a

b

#If we call them, they remember the saying that was used 
#when they were created by knights2:
a()    


b()
    





###Generators

def my_range(first=0, last=10, step=1):
    number = first
    while number < last:
        yield number
        number += step

my_range

ranger = my_range(1, 5)

for x in ranger:
    print(x)









###Using Decorators
#The function document_it() defines a decorator that will 
#do the following:
#• Print the function’s name and the values of its arguments
#• Run the function with the arguments
#• Print the result
#• Return the modified function for use

def document_it(func):
    def new_function(*args, **kwargs):
        print('Running function:', func.__name__)
        print('Positional arguments:', args)
        print('Keyword arguments:', kwargs)
        result = func(*args, **kwargs)
        print('Result:', result)
        return result
    return new_function

#define another function 
def add_ints(a, b):
    return a + b

add_ints(3, 5)

#You can apply the decorator manually
# manual decorator assignment
cooler_add_ints = document_it(add_ints) 
cooler_add_ints(3, 5)


#As an alternative to the manual decorator assignment above, 
# just add @decorator_name before the function that 
#you want to decorate:

@document_it
def add_ints(a, b):
    return a + b

add_ints(3, 5)


#You can have more than one decorator for a function. 
#Let’s write another decorator called square_it() 
#that squares the result:
    
def square_it(func):
    def new_function(*args, **kwargs):
        result = func(*args, **kwargs)
        return result * result
    return new_function


#The decorator that’s used closest to the function 
#runs first and then the one above it.

@document_it
@square_it
def add_ints(a, b):
    return a + b

    
add_ints(3, 5)















### Namespaces and Scope
animal = 'fruitbat'
def print_global():
   print('inside print_global:', animal)

#You can get the value of a global variable from within 
#a function:

print('at the top level:', animal)

print_global()

#But, if you try to get the value of the global variable 
#and change it within the function,you get an error:
#UnboundLocalError: local variable 'animal' referenced 
#before assignment

def change_and_print_global():
    print('inside change_and_print_global:', animal)
    animal = 'wombat'
    print('after the change:', animal)
   
change_and_print_global()


#If you just change it, it changes a different variable 
#also named animal, but this variable is inside the function:
    
def change_local():
    animal = 'wombat'
    print('inside change_local:', animal, id(animal))

change_local()

animal

id(animal)

#To access the global variable rather than the local one 
#within a function, you need to be explicit and use the 
#global keyword

animal = 'fruitbat'
def change_and_print_global():
    global animal
    animal = 'wombat'
    print('inside change_and_print_global:', animal)
    
animal

change_and_print_global()

#Python provides two functions to access the contents 
#of your namespaces:
#locals() returns a dictionary of the contents of the
# local namespace.
#globals() returns a dictionary of the contents of the 
#global namespace.


animal = 'fruitbat'
def change_local():
    animal = 'wombat' # local variable
    print('locals:', locals())


#The local namespace within change_local() contained only 
#the local variable animal.
animal

change_local()

#The global namespace contained the separate global variable 
#animal and a number of other things.
print('globals:', globals())


animal







###  Iterate over Code Structures with itertools

#chain() runs through its arguments as though they 
#were a single iterable:

import itertools
for item in itertools.chain([1, 2], ['a', 'b']):
    print(item)



#cycle() is an infinite iterator, cycling through its arguments:
for item in itertools.cycle([1, 2]):
    print(item)


#accumulate() calculates accumulated values. 
#By default, it calculates the sum:

for item in itertools.accumulate([1, 2, 3, 4]):
    print(item)


#You can provide a function as the second argument to 
#accumulate(), and it will be used instead of addition.
#This example calculates an accumulated product:
def multiply(a, b):
    return a * b    
    
for item in itertools.accumulate([1, 2, 3, 4], multiply):
    print(item)










### Print Nicely with pprint()

#The standard print() function dumps everything onto a 
#single line, which is hard to read for complex data. 
#The pprint (pretty print) module automatically formats 
#and indents complex data structures like dictionaries
# and lists across multiple lines.

from pprint import pprint
from collections import OrderedDict

#example 1
quotes = OrderedDict([('Moe', 'A wise guy, huh?'),('Larry', 'Ow!'),('Curly', 'Nyuk nyuk!'),])
print(quotes)
pprint(quotes)

#example 2
data = {
    "user": "developer_alpha",
    "status": "active",
    "metadata": {
        "id": 4092,
        "tags": ["python", "api", "backend"],
        "permissions": {"read": True, "write": False, "execute": False}
    }
}

print("--- Standard print() output ---")
print(data)

print("\n--- Pretty-printed pprint() output ---")
pprint(data)






### Unicode

#In the following example, we’ll write a test function 
#that takes a Python Unicode character, looks up its name, 
# and looks up the character again from the name (it should
# match the original character):
import unicodedata    
    
def unicode_test(value):
    import unicodedata
    name = unicodedata.name(value)
    value2 = unicodedata.lookup(name)
    print('value="%s", name="%s", value2="%s"' % (value, name, value2))


# Let’s try some characters, beginning with a plain ASCII letter:
unicode_test('A')

#ASCII punctuation:
unicode_test('$')

#A Unicode currency character:
unicode_test('\u00a2')


#Another Unicode currency character:
unicode_test('\u20ac')

#How can we specify that final é character in place = 'café' ?
#you see that the name E WITH ACUTE, LATIN SMALL LETTER 
# has the value 00E9.

#Let’s check with the name() and lookup() functions
#First give the code to get the name:
    
unicodedata.name('\u00e9')
# 'LATIN SMALL LETTER E WITH ACUTE'


unicodedata.lookup('LATIN SMALL LETTER E WITH ACUTE')

#Now, we can specify the string café by code or by name:
place = 'caf\u00e9'
place

place = 'caf\N{LATIN SMALL LETTER E WITH ACUTE}'
place










### Encode and Decode with UTF-8 


## 1. Encoding

#Let’s assign the Unicode string '\u2603' to the name snowman:
snowman = '\u2603'

snowman

len(snowman)

#let’s encode this Unicode character to a seq

ds = snowman.encode('utf-8')
    
len(ds)

ds


#You can use encodings other than UTF-8, but you’ll 
#get errors if the Unicode string can’t
#be handled by the encoding.

ds = snowman.encode('ascii')


#The encode() function takes a second argument to help you 
#avoid encoding exceptions.


#Use 'ignore' to throw away anything that won’t encode:
snowman.encode('ascii', 'ignore')

#Use 'replace' to substitute ? for unknown characters:
snowman.encode('ascii', 'replace')

#Use 'backslashreplace' to produce a Python Unicode 
#character string, like unicodeescape:
snowman.encode('ascii', 'backslashreplace')




## 2. Decoding

#Let’s create a Unicode string called place with the 
#value 'café':
    
place = 'caf\u00e9'
place

type(place)

#Encode it in UTF-8 format in a bytes variable called 
#place_bytes:
    
place_bytes = place.encode('utf-8')
place_bytes

type(place_bytes)


#Now, let’s decode that byte string back to
#a Unicode string:
    
place2 = place_bytes.decode('utf-8')
place2

#This worked because we encoded to UTF-8 and decoded 
#from UTF-8. 

#What if we told it to decode from some other encoding?

place3 = place_bytes.decode('ascii')

place4 = place_bytes.decode('latin-1')
place4

place5 = place_bytes.decode('windows-1252')
place5






### Format string using Old style with %

#%s string
#%d decimal integer
#%x hex integer
#%o octal integer , #numbering by 8 
#%f decimal float
#%e exponential float
#%g decimal or exponential float
#%% a literal %   #a fixed value

#passing an integer

'%s' % 42

'%d' % 42

'%x' % 42

'%o' % 42


# passing A float:
'%s' % 7.03

'%f' % 7.03

'%e' % 7.03

'%g' % 7.03



#Passing An integer and a literal %:
'%d%%' % 100



#Some string and integer concatenation:
actor = 'Richard Gere'
cat = 'Chester'
weight = 28
"My wife's favorite actor is %s" % actor

"Our cat %s weighs %s pounds" % (cat, weight)



#For variables, let’s define an integer, n; 
#a float, f; and a string, s:
n = 42
f = 7.03
s = 'string cheese'
#Format them using default widths:
'%d %f %s' % (n, f, s)



#Set a minimum field width of 10 characters for each variable,
# and align them to the right, filling unused spots on the 
#left with spaces:
'%10d %10f %10s' % (n, f, s)

#Use the same field width, but align to the left:
'%-10d %-10f %-10s' % (n, f, s)




#This time, the same field width, but a maximum character 
#width of 4, and aligned to the right. 
#This setting truncates the string, and limits the float 
#to 4 digits after the decimal point:
'%10.4d %10.4f %10.4s' % (n, f, s)

#The same song as before, but right-aligned
'%.4d %.4f %.4s' % (n, f, s)

#Finally, get the field widths from arguments rather than 
#hard-coding them:
    
'%*.*d %*.*f %*.*s' % (10, 4, n, 10, 4, f, 10, 4, s)    
    
    
    
  
    
  
    
  
    
  
 

### Formatting string with {} 

#new style formatting is recommended if you’re using Python 3.
n = 42
f = 7.03
s = 'string cheese'

'{} {} {}'.format(n, f, s)

#The value 0 referred to the first argument, f, whereas 1 
#referred to the string s, and 2 referred to the last argument,
# the integer n.

'{2} {0} {1}'.format(f, s, n)


#The arguments can be a dictionary or named arguments, 
#and the specifiers can include their names:
'{n} {f} {s}'.format(n=42, f=7.03, s='string cheese')

d = {'n': 42, 'f': 7.03, 's': 'string cheese'}

#In the following example, {0} is the entire dictionary, 
#whereas {1} is the string 'other' that follows the dictionary:

'{0[n]} {0[f]} {0[s]} {1}'.format(d, 'other')


#allows a type specifier after the :
'{0:d} {1:f} {2:s}'.format(n, f, s)

#In this example, we’ll use the same values, but as named 
#arguments:
'{n:d} {f:f} {s:s}'.format(n=42, f=7.03, s='string cheese')

#Minimum field width 10, right-aligned (default):
'{0:10d} {1:10f} {2:10s}'.format(n, f, s)

#the > characters make the right-alignment more explicit:
'{0:>10d} {1:>10f} {2:>10s}'.format(n, f, s)


#Minimum field width 10, left-aligned:
'{0:<10d} {1:<10f} {2:<10s}'.format(n, f, s)


#Minimum field width 10, centered:
'{0:^10d} {1:^10f} {2:^10s}'.format(n, f, s)
   
#the precision value (after the decimal point
#the number of digits after the decimal for floats, 
#and the maximum number of characters for strings, 
#but you can’t use it for integers:
'{0:>10d} {1:>10.4f} {2:>10.4s}'.format(n, f, s)  









### glob.glob

import glob

# Returns a list of filenames like ['data.txt', 'notes.txt']
txt_files = glob.glob("*.txt")
print(txt_files)

# Searches for all .csv files across all subdirectories
all_csv_files = glob.glob("data/**/*.csv", recursive=True)
print(all_csv_files)

# Matches file_1.jpg, file_2.jpg, but NOT file_10.jpg
numbered_files = glob.glob("file_[0-9].jpg")

# Matches log_A.txt or log_B.txt where only one character varies
single_char_logs = glob.glob("log_?.txt")




#setting working directory
import os
os.getcwd()    #gettinh current working directory
work_path="g:\\master"
os.chdir(work_path)

import glob

#find all the files starting with specific long id.
mhd_path = glob.glob(
    'data-unversioned/part2/luna/subset*/{}.mhd'.format('1.3.6.1.4.1.14519.5.2.1.6279.6001.105756658031515062000744821260')
)

mhd_path

mhd_path[0]












### Match with Regular Expressions
import re

#Here, 'You' is the pattern and 'Young Frankenstein' is 
#the source—the string you want to check. match() checks 
#whether the source begins with the pattern.

result = re.match('You', 'Young Frankenstein')

if result:
    print(result.group())
    
result = re.match('You', 'Frankenstein Young')

if result:
    print(result.group())
    
#For more complex matches, you can compile your pattern
# first to speed up the match later:
    
youpattern = re.compile('You')

#Then, you can perform your match against the compiled pattern:
    
result = youpattern.match('Young Frankenstein')

if result:
    print(result.group())


source = 'Young Frankenstein'

m = re.match('.*Frank', source)


# . means any single character.
# * means any number of the preceding thing. Together,
# .* mean any number of characters
# Frank is the phrase that we wanted to match, somewhere.

if m:
    print((m.group()))
    
    
    
    
    







###Using search(), findall() for string

#You can use search() to find the pattern 'Frank' anywhere
# in the source string 'Young Frankenstein', without the 
#need for the .* wildcards:

#First match with search()   

import re    

source = 'I love Python so'

m = re.search('love', source)
if m: # search returns an object
    print(m.group())


#All matches with findall()



#The preceding examples looked for one match only.
# But what if you want to know how many instances of 
#the single-letter string 'o' are in the string?
z = re.findall('o', source)
z # findall returns a list

print('Found', len(z), 'matches')

#How about 'o' followed exactly any 1 character?
z = re.findall('o.', source)
z


#he character after 'o' is optional with ?:
    
z = re.findall('o.?', source)
z








###Split and replace patterns using split() and sub()

#split a string into a list by a pattern


import re

source = 'I love Python programming'

p = re.split('n', source)
p


#Replace at matches with sub()

r = re.sub('n', '?', source)
r

