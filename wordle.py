#!/usr/bin/env python
# coding: utf-8

# In[29]:


import random


# In[30]:


words =[]
f = open(file= 'words.txt',mode = 'r')
for line in f:
    words.append(line.rstrip())


# In[31]:


list(words)


# In[32]:


Wordtoguess= random.choice(words)


# Things to account for:
# 
# The misplaced letters in the player’s guess
# 
# The incorrect letters in the player’s guess
# 
# The max number of turns we will allow
# 
# The number of turns the player has currently made

# In[33]:


Misplaced = []
Incorrect = []
Turns = 5
Current_number_of_turns = 0


# In[34]:


print("Welcome to Basics!")
print("There are 5 Letters to each word, try to guess them all!")
print("Number of turns left:",Current_number_of_turns)


# In[ ]:


while Turns > Current_number_of_turns:
    The_guess= input("Your Guess: ").lower()
    if not The_guess.isalpha():
        print("Invalid, please use only letters")
    elif not len(The_guess) == 5:
        print("Only use words of 5 letters")
    
    Current_number_of_turns+=1
    
    index = 0
    for c in The_guess:
        if c == Wordtoguess[index]:
            print(c)
            if c in Misplaced:
                Misplaced.remove(c)
        elif c in Wordtoguess:
            Misplaced.append(c)
            print("_" , end= " ")
        elif c not in Wordtoguess:
            Incorrect.append(c)
            print("_",end = " ")
            
    print("Misplaced", set(Misplaced))
    print("Incorrect",set(Incorrect))
    print("You have ", Turns - Current_number_of_turns, " left" )
    
    if Wordtoguess == The_guess:
        print("Congratulations, you won. The word was, " Theguess)
        
    if Turns == Current_number_of_turns:
        print("Whoops! You lost!. The word was ", Wordtoguess)
        break
        
    


# In[ ]:




