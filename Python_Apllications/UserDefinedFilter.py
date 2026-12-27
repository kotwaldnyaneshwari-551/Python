def CheckEven(No):
    return(No % 2 == 0)

def filterX(Task, Elements):
    Result = [] #list()

    for no in Elements:  #that travel whole data without range
        Ret = Task(no)

        if(Ret == True):
            Result.append(no)

    return Result

def main():
    Data = [1,2,3,4,5,6]

    print("Input data:",Data)

    FData = list(filterX(CheckEven,Data)) #kay kam karaychay , kashavr karaychay

    print("Data after filter:",FData)
    
if __name__ == "__main__":
    main()