import time
def SumEven(No):
    Sum = 0

    for i in range(2,No,2):
        Sum = Sum + i

    print("Sum of even elements : ",Sum)

def SumOdd(No):
    Sum = 0

    for i in range(1,No,2):
        Sum = Sum + i

    print("Sum of odd elements : ",Sum)

def main():
    start_time = time.perf_counter()

    SumEven(20000000)
    SumOdd(20000000)

    end_time = time.perf_counter()

    print(f"Time required : {end_time - start_time:.4f}") #f print formated .4f is after decimal 4 didgit

if __name__ == "__main__":
    main()