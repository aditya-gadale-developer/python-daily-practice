import os
import time
def SumCube(No):
    Sum = 0
    print("pid is :",get.pid())
    for i in range(1,No+1):
        Sum =Sum + (i**3)


    return Sum 

def main():
    Start_time = time.perf_counter()
    Data = [10000000,20000000,30000000,40000000]
    Result = []

    for no in Data:
        Ret = SumCube(no)
        Result.append

    print(Result)

    end_time = time.perf_counter()
    
    print(f"time required{end_time-Start_time:})

if __name__=="__main__":
    main()