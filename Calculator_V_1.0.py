# Theo Burkhalter 
# May 14,2025 
# Calulator. 
# This program will Calculate any given expresstion 
# by giving an answer according to the input. 

import os # calling the system to play sound. 
answer = 0  # this is the answer where it will be passed as a new value. 
history_list = []# the emty list of the history. 


# funtion contract
# purpose checking if an expession is a given number and if not letting user know to allow them to renter.
# input expression by calling the input 
# output retun True or print false
def check_for_error(check_error): # passing an argument
    acceptable_values = ["1","2","3","4","5","6","7","8","9","+","-","*","/","="," "] # this is the only acceptable values my program will take.
    for char in check_error: #the forloop is check every character(char) in the expreesstion 
        if char not in acceptable_values: #now checking if the Given characters of expression It's value exists in the acceptable list of valid number sign.
            print('sorry that is not an expresstion'.upper()) # makes all the words uppercase.
            break # breaks the program as soon as an Invalid value is detected in the forloop and breaks the program. 
# check_for_error(expression)
#works 

# funtion contract 
# name Detect_opprator
# purpose takes the given expresstion and finds the operator
# input expresstion 
# output returns which ever operator

def detect_operator(equation): 
    acceptable_opperator = ["+","-","*","/","="] # those are the acceptable opprator 
    for char in equation: # check against the expresstion for a Character of a single operator using a for loop. 
        if char in acceptable_opperator: # if the Character that the forloop loops over and its an valid operator that exist in the list. 
                return(char) # return the operator without printing it
    return None # return noting if character does not find operator. 

# print(detect_operator(expression)) # calling the funtion by passing the user input. 

# function contract
# purpose takes the 2 number by forlooping over the the range of the number. If a period is found cast as floats else cast into int. 
# input split_equation
# output : returns a tuple of values
def split_value(split_equation): # the aguaments will be plug in as expresstion know as user input
    char = detect_operator(split_equation) # definding that Character is in the list of detective operator. 
    if char == None: # no number found of int than return none, none for each of the list vaules. 
        return [None,None] # return none value if 
    numbers = split_equation.split(char) # finds the numbers and removes the operator and put the number in the new list. 
    for i in range(0,len(numbers)): # goiing the whole range
        if ('.' in numbers[0]) and ('.' in numbers[1]):
            num1 = float(numbers[0])
            num2 = float(numbers[1])
            return (num1,num2) # returns the list that has been tured to foat. 
        elif '.' in numbers[0]:
            num1 = float(numbers[0])
            num2 = int(numbers[1])
            return(num1,num2) #return scond number into float and the frst into int
        elif '.' in numbers[1]:
            num1 = int(numbers[0])
            num2 = float(numbers[1])
            return (num1,num2) # returns first number float and the seond number into int. 
        else:
            num1 = int(numbers[0])
            num2= int(numbers[1])
            return (num1,num2) # turns both numbers into int. 

    # if len(numbers) == 2:  # if there are two numbers found than do,
    #     num1 = int(numbers[0]) # stting first number to first of the list. 
    #     num2 = int(numbers[1]) # stting second number to second of the list. 
    #     return(num1,num2) # returns the tuple of the number1 and number2
    else:
        return(None,None) # if none are ture return nothing. 

    # new_list = (split_expresstion)
    # new_answer = int(split_expresstion[0]) + int(split_expresstion[1])
# print(split_value(expression))# passing the expresstion as the user input into the funnntion. 


#Funtion contract: 
#name adding_numbers
#purpose Passes an expression when appropriate sign 
#input number_1 and number2
#output the answer of the calculated number. 

def adding_number(tuple_of_values):# calling the funtion accepting an augaments of tuple
    global answer# global answer so that the funtion can accsess it. 
    add_numbes = tuple_of_values[0]+tuple_of_values[1] # going in the index of turple and takes the index of numbers and calucated it. 
    print(add_numbes) #print out the subtracted number as the answer. 
    answer = add_numbes # assign the answer to a new variable called answer. 
    return(answer)
# adding_number(split_value(expression))  # passing the split funtion that the expression has aready been splitted. 

#Funtion contract: 
#name subtract_number
#purpose subtract numbers when giving a turple
#input turple
#output the answer of the calculated number. 

def subtract_number(tuple_of_values):
    global answer # global answer so that the funtion can accsess it. 
    subtract_numbes = tuple_of_values[0] - tuple_of_values[1] # going in the index of turple and takes the index of numbers and calucated it. 
    print(subtract_numbes) #print out the subtracted number as the answer. 
    answer = subtract_numbes # assign the answer to a new variable called answer. 
    return(answer)
# subtract_number(split_value(expression)) # passing the split funtion that the expression has aready been splitted. 



# Funtion contract: 
# name multiplication_number
# purpose Passes an turple of numbers and multiply them 
# input turple 
# output the answer of the calculated number. 

def multiplication_number(tuple_of_values): # the turple of numbers
    global answer # global answer so that the funtion can accsess it. 
    muti_numbes = tuple_of_values[0] * tuple_of_values[1] # going in the index of turple and takes the index of numbers and calucated it. 
    answer = muti_numbes # prints the answer of the given of expresstion. 
    print(answer) # set answer to the the anser Variable. 
    return(answer)
# multiplication_number(split_value(expression)) # passing the split funtion that the expression has aready been splitted. 



# function contract divide_number
# purpose takes numbers and devide it. 
# input tuple of value
# output the output answers. 
def divide_number(tuple_of_values):
    global history_list
    global answer # global answer so that the funtion can accsess it. 
    try:
        divid_numbes = tuple_of_values[0] / tuple_of_values[1] # going in the index of turple and takes the index of numbers and calucated it. 
        answer = divid_numbes # prints the answer of the given of expresstion. 
        print(answer) # set answer to the the anser Variable.
        return(answer) # return the values and hold on to it so that it can be called later. 
    except: # this is for if the number is Divided by, zero which is a value erro. 
        print("could not dive by the number " + expression)
        return answer 
    # using the try and except you can expect an eoor so that python won't crash the whole prgram instead it can let user know someting is wrong. 

    # history_list.append(lis t(str(answer)))
# divide_number(split_value(expression))

# funtion contract
# name calculator_all
# purpose detect the Operation and pass it to the appropriate function 
# input (expresstion)
# output answer

def calculator_all(expression): # calling the funtion accpting expresstion 
    operator = detect_operator(expression) # setting a Variable attaching it with the function that can be calle. 
    values = split_value(expression)
    if operator == "+":
        adding_number(values)
        update_history(expression,answer)
    elif operator == "-":
        subtract_number(values)
        update_history(expression,answer)
    elif operator == "*":
        multiplication_number(values)
        update_history(expression,answer)
    elif operator == "/":
        divide_number(values)
        update_history(expression,answer)
    # calling all the funtions with updating history to put this funtion at work 
# calculator_all(expression)

# work on while loops. Tonight. 

# function contract 
# purpose Adds the answers and the expression into its own nested list 
# examples [[expresstion,answer]]
        #  [[expresstion,answer]]
# input expresstion and answer 
# output:  the nested list. 
def update_history(equation,answer):
    global history_list 
    global expression
    sub_list = []
    if equation != "history":
        sub_list.append(equation)
        sub_list.append(answer)
        history_list.append(sub_list)

    #     for i in equation:    # your goal is to try to remove the emty list from sublist
    #         # you are going to need to use forllop to help you go over the string of eqation but rember using the string might be 
    #         # a little bit different. 
        # sub_list.remove("history")
        # sub_list.remove(answer)
            # if "" in equation:
            #     sub_list.remove([])
            #     return sub_list
    
    return(history_list) # returns a hidden history that ca




# funtion_contract
# name check_user_work
# purpose having the Calculator and once is calculated store the answer as an answer so I can be called later under check_my_answer funtion
# input expresstion 
# output the answer 
def check_user_work(expression):
    operator = detect_operator(expression)
    values = split_value(expression)
    if operator == "+":
       answer = adding_number(values)
    elif operator == "-":
       answer = subtract_number(values)
    elif operator == "*":
       answer = multiplication_number(values)
    elif operator == "/":
        answer = divide_number(values)

    return answer



# funtion contract
# name check_my_answer
# purpose check an expression against the Calculator with the new funtion called check my user work wwhich 
# instead of updating history we updated and Assigned each values into the answer so that it can be called later. 
# input expression 
# output True or False 

def check_my_answer(equation):
    equation = input("enter an equation to check")
    if "=" in equation: # if = sign is found and is = to number than.
        split_equation_list = equation.split("=") #split where the = sign and return it to a list
        # print(split_equation_list) 
        user_answer = int(split_equation_list[1])
        real_answer = check_user_work(split_equation_list[0])
        if user_answer == real_answer:
            print("thats right")
            os.system("afplay /System/Library/Sounds/Funk.aiff")

        else:
            print("thats wrong the real answer is " + str(real_answer))
            os.system("afplay /System/Library/Sounds/Bottle.aiff")
        # explore split funtions and more 
    # value = calculator_all(value)

        # if value == calculator_all(value):
        #     print(True)
        # else:
        #     print(False)
# TO DO 
# Everytime the while loop runs a emety list is created find out how to only print one  expression and answer instead of emty list. 
# example when when expression == 3+3 it would retun
# [[3+3][]] instead of what it should be [[3+3]]



calculating = True # calculating is the program power on and power off botton. When its tur it runs when its not true quit. 
while calculating == True: # during the power on of when calculating is ture run the prgram. 
    expression = input("Enter an expresstion here \n")  # allowing users to enter a input expresstion
    if expression == "quit": # if user wants to quit ennter quit 
        calculating = False # when user enters qut setting the calulating Variables that run the program to false so the loop quit. 
    elif expression == "history":
        if "history" in expression:
            history = print(update_history(expression,answer))
            expression = expression.replace("history",str(history))
    elif 'answer' in expression: # if the string of answer is passed in the Terminal change it to answer. 
        expression = expression.replace('answer', str(answer)) # replaceing the string answer and change that as the answer Variable. 
        check_for_error(expression) # calling the funtions. 
        detect_operator(expression)
        calculator_all(expression)
    elif expression == "check": # if expression = check my answer go to check my answer. 
        
        check_my_answer(expression)
        
    else:
        check_for_error(expression)
        detect_operator(expression) # calling the funtion by passing the user input. 
        calculator_all(expression)

# Work on everytime when there is a answer in the expresstion it will update the list. 

#learning (Regular expressions)
# can you chooose a split values and added to a list or someting or set it as a new values so that you can call it later. 