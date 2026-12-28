from functools import reduce

Checkeven = lambda No:(No % 2 == 0)
   
Increment = lambda No:No + 1
    

Addition = lambda A,B:A + B


def main():
    Data = [1,2,3,4,5,6]

    print("input Data: ", Data)

    FData = list(filter(Checkeven, Data))

    print("Data after Filter: ", FData)

    MData = list(map(Increment,FData))

    print("Data after Map: ", MData)

    RData = reduce(Addition,MData)

    print("Data after Reduce",RData)

if __name__=="__main__":
    main()
