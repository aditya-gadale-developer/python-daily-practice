def Checkeven(No):
    return(No % 2 == 0)

def Increment(No):
    return No + 1

def main():
    Data = [1,2,3,4,5,6]

    print("input Data: ", Data)

    FData = list(filter(Checkeven, Data))

    print("Data after Filter: ", FData)

    MData = list(map(Increment,FData))

    print("Data after Map: ", MData)

if __name__=="__main__":
    main()
