import Arithmetic

def main():
    Value1 =int(input("enter first number:")) 
    Value2 =int(input("enter second number:")) 


    Ans = Arithmetic.Addition(Value1 , Value2)
    print("Addition is :", Ans)

    Ans = Arithmetic.Subtraction(Value1 , Value2)
    print("Subtraction is :", Ans)

if __name__ == "__main__":
    main()
