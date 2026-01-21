row = int(input("Enter number of rows: "))
col = int(input("Enter number of columns: "))

print(f"This block of {row} rows x {col} columns:")

for i in range(row):
    for j in range(col):
        print("o", end="")
    print()
