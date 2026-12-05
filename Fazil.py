
def main():
    run = True
    while run:
        E, B = input().split()
        if int(E)>0 and int(B)>0:
            print(int(E)*int(B))
            run = False
        else:
            print('please inter positive integers.')
if __name__ == "__main__":
    main()
