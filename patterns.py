n=5
for r in range(n):
    for c in range(n):
        #print(r,"->",c,end=" ")
        print("*",end=" ")
    # if(r==0):
    #     break
    print()

n=6
for r in range(n):
    for c in range(n):
        #print(r,"->",c,end=" ")
        #print("*",end=" ")
        if r==0 or c==0 or r==n-1 or c==n-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()