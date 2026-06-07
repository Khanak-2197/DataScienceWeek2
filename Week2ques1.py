def unique(arr):
    sol = []
    
    for x in arr:
        if x not in sol:
            sol.append(x)
    return sol

arr = eval(input())

ans = unique(arr)

print(ans)