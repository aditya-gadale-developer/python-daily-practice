import Marvellouslist
def Summation(Values):
    Sum = 0
    
    for X in Values:
        Sum = Sum + X
    
    return Sum

def main():
    Data = []

    Size = int(input("Enter Number of Elements: "))

    print(" please Enter the Elements: ")


    for i in range(Size):
        No = int(input())
        Data.append(No)

    Answer = Marvellouslist.Summation(Data)

    print("Summation is :",Answer)

if __name__=="__main__":
    main()