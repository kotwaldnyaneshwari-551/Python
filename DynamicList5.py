def Summation(Values):
    Sum = 0

    for X in Values:
        Sum = Sum + X

    return sum

def main():
    data = []

    size = int(input("Enter Number of Elemets:"))

    print("Please enter the Elements:")


    for i in range(size):
        No = int(input())
        data.append(No)

    Answer = Summation(data)

    print("summation is:",Answer)

if __name__ == "__main__":
    main()