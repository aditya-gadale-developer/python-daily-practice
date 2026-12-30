from MarvellousTools import *
Chkeven =lambda  No:No % 2 == 0
    
Increment = lambda No:No + 1

Addition = lambda A,B: A + B


def main():
    Data = [1,2,3,4,5,6]

    print("input Data:",Data)

    FData = list(filterX(Chkeven,Data))

    print("Data After Filter:",FData)

    MData = list(mapX(Increment,FData))

    print("Data After map: ",MData)

    RData = reduceX(Addition,MData)
    
    print("the Data After reducing: ",RData)


if __name__=="__main__":
    main()