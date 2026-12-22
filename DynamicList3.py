def main():
    data = []

    size = int(input("Enter Number of Elemets:"))

    print("Please enter the Elements:")


    for i in range(size):
        No = int(input())
        data.append(No)

    Sum = 0

    for X in data:
        Sum = Sum + X

    print("summation is:",Sum)

if __name__ == "__main__":
    main()