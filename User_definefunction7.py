def Addition(No1,No2):
    Result = 0
    Result = No1 + No2
    return Result

def Substraction(No1,No2):
    Result = 0
    Result = No1 - No2
    return Result

def main():
    value1 = int(input("Enter the first number : "))
    value2 = int(input("enter the second number : "))

    Ans = Addition(value1,value2)
    print("Addition is : ", Result)

    Ans= Addition(value1,value2)
    print("Substraction is : ", Result)
    

if __name__ == "__main__":
    main()