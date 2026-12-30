# full square pattern
n = 5
for r in range(n):
    for c in range(n):
        #print(r,"->",c,end=" ")
        print("*",end=" ")
    print()

# hallow square pattern
n = 5
for i in range(n):
    for j in range(n):
        if i==0 or j==0 or i==n-1 or j==n-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()

# right angled triangle pattern
n = 5
for r in range(n):
    for c in range(r+1):
        #print("*",end=" ")
        #print(c,end=" ")
        print(r,end=" ")
    print()

# equilateral triangle pattern
n = 5
for r in range(n):
    for s in range(n-r-1):
        print(" ", end=" ")
    for c in range(2*r+1):
        print("*", end=" ")
    print()

# Hollow equilateral triangle pattern
n = 5
for r in range(n):
    for s in range(n-r-1):
        print(" ", end=" ")
    for c in range(2*r+1):
        if r == 0 or r == n-1 or c == 0 or c == 2*r:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()  

# inverted equilateral triangle pattern
n = 5
for r in range(n):
    for s in range(r):
        print(" ", end=" ")
    for c in range(2*n-1-2*r):
        print("*", end=" ")
    print()

# Inverted hollow equilateral triangle
n = 5
for r in range(n):
    for s in range(r):
        print(" ", end=" ")
    for c in range(2*n-1-2*r):
        if r == 0 or c == 0 or c == 2*n-2-2*r:
            print("*", end=" ")
        else:
            print(" ", end=" ")

    print()

# diamond pattern
n = 5
# Upper
for r in range(n):
    for s in range(n-r-1):
        print(" ", end=" ")
    for c in range(2*r+1):
        print("*", end=" ")
    print()
# Lower 
for r in range(1, n):
    for s in range(r):
        print(" ", end=" ")
    for c in range(2*n-1-2*r):
        print("*", end=" ")
    print()

# Hollow diamond pattern
n = 5
# Upper
for r in range(n):
    for s in range(n-r-1):
        print(" ", end=" ")
    for c in range(2*r+1):
        if c == 0 or c == 2*r:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()
# Lower 
for r in range(1, n):
    for s in range(r):
        print(" ", end=" ")
    for c in range(2*n-1-2*r):
        if c == 0 or c == 2*n-2-2*r:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()