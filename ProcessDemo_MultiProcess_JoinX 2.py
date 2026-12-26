import multiprocessing
import os

def SumEven():
    print("SumEven process started with PID :", os.getpid())
    print("PID of parent of SumEven is:", os.getppid())

def SumOdd():
    print("SumOdd process started with PID :", os.getpid())
    print("PID of parent of SumOdd is:", os.getppid())
   
    

def main():
    print("Main process started with PID:",os.getpid())
    print("PID of parent process of main process is:",os.getppidget)

    t1 = multiprocessing.Process(target = SumEven )  #t1 thread define kelay
    t2 = multiprocessing.Process(target = SumOdd  )   #t2 thread define kelay

    t1.start() #t1 start chi request
    t2.start() #t2 start chi request



    t1.join()
    t2.join()

    print("Main process Terminated")
if __name__ == "__main__":
    main()