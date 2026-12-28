def Checkeven(No):
    if(No % 2 == 0):
         return True
    else:
         return False 
      
Result = Checkeven(11)


if(Result == True):
    print("it is Even Number")

else:
    print("it is odd Number")