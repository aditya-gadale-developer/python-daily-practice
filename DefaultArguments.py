def Area(Radius, pi):
    Result = None
    Result = pi * Radius * Radius
    return Result


def main():
    Ans = Area(10.5,3.14)
    print("The Area of circle is: ",Ans)

    Ans = Area(pi=3.14,Radius=10.5)
    print("The Area of circle is: ",Ans)
    



if __name__=="__main__":
    main()