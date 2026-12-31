import multiprocessing 
import os
def SumEven(No):
 
    print("sumEven process Started with Pid: ",os.getpid())
    print("pid of parent of SumEven is :",os.getppid())


def SumOdd(No):
    print("sumEven process Started with Pid: ",os.getpid())
    print("pid of parent of Sumodd is :",os.getppid())

    
       

def main():
    print("main process Started with pid:",os.getpid())
    print("PID of parent process of main process is :",os.getppid())

    t1 = multiprocessing.Process(target=SumEven)
    t2 = multiprocessing.Process(target=SumOdd)

    t1.start()
    t2.start()

    t1.join()
    t2.join()
   
    print("main process Terminated..")

if __name__=="__main__":
    main()