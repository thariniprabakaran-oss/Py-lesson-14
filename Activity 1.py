#Take input from the user
a=input('Enter a word: ')
#Program to chech break ketword
for i in a:
    if(i=="a"):
        #Display result
        print("A is found.")
        break #Break statement
    else:
        #Display result 
        print("A not found.")