import time
import threading
def SumEven(No):
    Sum = 0
    print("SumEven thread started")
    for i in range(2,No,2):
        Sum = Sum + i

    print("Sum of even elements : ",Sum)

def SumOdd(No):
    print("SumOdd thread started")
    Sum = 0

    for i in range(1,No,2):
        Sum = Sum + i

    print("Sum of odd elements : ",Sum)

def main():
    print("Main thread started")
    start_time = time.perf_counter()

    t1 = threading.Thread(target = SumEven , args=(900000,))  #t1 thread define kelay
    t2 = threading.Thread(target = SumOdd , args=(900000,))   #t2 thread define kelay

    t1.start() #t1 start chi request
    t2.start() #t2 start chi request

    end_time = time.perf_counter()

    print(f"Time required : {end_time - start_time:.4f}") #f print formated .4f is after decimal 4 didgit
    print("Main thread Terminated")
if __name__ == "__main__":
    main()