#Take user input
a = input ("Enter a word: ")
#Program to check break keyword
for i in a:
    if (i == 'A' or i == 'a'): #iterate for loop
        #Display result
        print('A is found')
        break #break statement
    else:
        #Display result
        print('A not founnd')