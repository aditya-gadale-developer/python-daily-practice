Checkeven = lambda No : (No % 2 == 0)
    

def main():
    Data = [1,2,3,4,5,6]

    print("input Data: ", Data)

    FData = list(filter(Checkeven, Data))

    print("Data after Filter: ", FData)


if __name__=="__main__":
    main()
