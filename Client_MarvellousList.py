import MarvellousList
def main():
    data = []

    size = int(input("Enter Number of Elemets:"))

    print("Please enter the Elements:")


    for i in range(size):
        No = int(input())
        data.append(No)

    Answer = MarvellousList.Summation(data)

    print("summation is:",Answer)

if __name__ == "__main__":
    main()