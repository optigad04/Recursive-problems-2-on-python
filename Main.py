def climb_stairs(n):
    if n ==0 or n ==1:
        return 1
    return climb_stairs(n-1) + climb_stairs(n-2)

n = int(input("Enter the number of stairs: "))

if n < 0:
    print("Please enter 0 or a positive number")
else:
    print("Total number of possible ways:", climb_stairs(n))
    