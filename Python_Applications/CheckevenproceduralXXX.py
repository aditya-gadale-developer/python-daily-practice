def Checkeven(No):
    return(No % 2 == 0) # here it works as the return will define the statement is true or false 
                        #and then after this they return the true or false condition based on the number 
         
      
Result = Checkeven(11)


if(Result == True):
    print("it is Even Number")

else:
    print("it is odd Number")