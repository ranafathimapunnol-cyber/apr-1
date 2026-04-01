#[practice]
def coe(n):
    if n == 0:
        return [1]
    else:
        prev = coe(n - 1)
        curr = [1]
        for i in range(1, n):
            curr.append(prev[i - 1] + prev[i])
        curr.append(1)
        return curr
        
# Example usage:
n = 5
print(coe(n))  # Output: [1, 5, 10, 10, 5, 1]   
