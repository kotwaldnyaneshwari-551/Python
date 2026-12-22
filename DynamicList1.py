def main():
    data = []

    size = int(input("Enter Number of Elemets:"))

    print("Please enter the Elements:")


    for i in range(size):
        No = int(input())
        data.append(No)

    print("User entered data:",data)

if __name__ == "__main__":
    main()