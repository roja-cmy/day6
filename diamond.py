rows = int(input("Enter number of rows: "))

# Upper half
for i in range(rows):
    
    for j in range(rows - i - 1):
        print(" ", end="")
    
    ch = 65
    
    for k in range(2 * i + 1):
        print(chr(ch), end="")
        ch += 1
    
    print()

# Lower half
for i in range(rows - 2, -1, -1):
    
    for j in range(rows - i - 1):
        print(" ", end="")
    
    ch = 65
    
    for k in range(2 * i + 1):
        print(chr(ch), end="")
        ch += 1
    
    print()