#***SEQUENCE GAME***
# ---- Instructions ----
# 1. For every 5th number, enter 0
# 2. Players A and B take turns
# 3. Start from 1 and follow the sequence

def funa(i):
    try:
        a=int(input("A turn to enter no."))
    except ValueError:
        print('Enter valid input..')
        return None
    if(i%5==0 and a!=0):
        print('You entered wrong,come again!')
        return None
    return a
   
def funb(i):
    try:
        b=int(input("B turn to enter no."))
    except ValueError:
        print('Enter valid input..')
        return None 
    if(i%5==0 and b!=0):
          print('You entered wrong, come again!')
          return None
    return b

print('\n🎮 HELLO! WANNA BEGIN GAME 🎮')
print('1.* FOR EVERY 5TH COUNT, ENTER 0 TO PROCEED*')
print('2.*PLAYERS A AND B ROLES ARE TAKEN BY YOU*')
print('START FROM 1... FOLLOW THE SEQUENCE...\n')

n=int(input("Enter range limit: "))
i=1
while i <= n:
    a=funa(i)
    if(a is not None):
       pass
    else:
        break
    
    if i==a and i%5!=0:
        pass
    elif a==0 and i%5==0:
        pass
    else:
        print('You r wrong!')
        break
    i+=1
    
    b=funb(i)
    if(b is not None):
      pass
    else:
        break
    i+=1
    
    if(b-a)==1 or (a-b)==1:
        pass
    elif(b-a)==b or (b-a)==-a:
        pass
    else:
       print('You lose! Your step is wrong!')
       break
print('\nGame over...!,start again....')
