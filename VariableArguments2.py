def Display(*No):
    print(No)
    print(type(No))
    print(len(No))

def main():
    Display(11,56.78,"Jui",True) #Tuple is heterogeneous

if __name__ == "__main__":
    main()
