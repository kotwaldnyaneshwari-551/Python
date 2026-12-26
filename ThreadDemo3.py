import threading
def Demo():
    print("Inside Demo:",threading.get_ident()) #ident stands for identity of thread
    

def main():
    print("Inside main:",threading.get_ident()) #ident stands for identity of thread
    t1 = threading.Thread(target = Demo)    
    t1.start()

if __name__ == "__main__":
    main()