#python Demo.py
#python Demo.py --h
#python Demo.py --u
#python Demo.py 21.7

import sys

def main():
    if (len(sys.argv) ==1 ):
        print("Unable to processed")
        print("Use --h for getting help")
        print("Use --u for getting the uasage of automation script")
        return 

    if(len(sys.argv)== 2):
        if(sys.argv[1] == "--h" or sys.argv[1] == "--H"):
            print("for division enter two numbers separated by space")
            print(f"Example : python {sys.argv[0]} 21 7" )
            return
        
        elif(sys.argv[1] == "--u" or sys.argv[1] == "--U"):
            print(f"Usage : python {sys.argv[0]} 21 7" )
            print("first argument:Any Integer")
            print("second argument:Any Integer")
            return
            
        else:
            print("Invalid flag : use either --h or --u")
            return

    if(len(sys.argv) != 3):
        print("Invalid Number of Arguments")
        return
    
    print("-"*40)
    print("---- Marvellous Automation System ----")
    print("-"*40)

    No1 = int(sys.argv[1])
    No2 = int(sys.argv[2])

    Ans = No1 / No2
    print("Division is:",Ans)

    print("-"*40)
    print("-------------- Thank You --------------")
    print("-"*40)

if __name__ == "__main__":
    main()