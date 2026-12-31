
#Serial processing

def Add(A,B):
    Ans = A + B
    print("Addition is :",Ans)


def Sub(A,B):
    Ans = A - B
    print("Substraction is :",Ans)


def main():
    print("main thread Started")
    
    Add(11,10)
     
    Sub(11,10)

    print("main thread Terminated")



if __name__=="__main__":
    main()
