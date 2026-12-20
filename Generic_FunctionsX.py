def Addition(No1, No2): #python is loosly coupled and dynamic
    Result = None
    Result = No1 + No2
    return Result

def main():
    Ans = Addition(10,11)
    print(Ans)

    Ans = Addition(10.2, 11.2)
    print(Ans)

    Ans = Addition("Jay", "ganesh") #concatintion Jayganesh
    print(Ans)

if __name__ == "__main__":
    main()
