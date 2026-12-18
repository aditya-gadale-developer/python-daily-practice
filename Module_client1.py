import Arithmatic

def main():
    value1 = int(input("Enter the first number : "))
    value2 = int(input("enter the second number : "))

    Ans = Arithmatic.Addition(value1,value2)
    print("Addition is : ", Ans)

    Ans= Arithmatic.Substraction(value1,value2)
    print("Substraction is : ", Ans)
    

if __name__ == "__main__":
    main()