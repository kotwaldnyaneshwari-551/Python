def summation(Values):
    print("values from summation function:",Values)



def main():
    data = []

    size = int(input("Enter Number of Elemets:"))

    print("Please enter the Elements:")


    for i in range(size):
        No = int(input())
        data.append(No)

    summation(data)
    
if __name__ == "__main__":
    main()