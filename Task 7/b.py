def c_p_NN(n):
    product = 1
    for i in range(1,n+1):
        product *= i**3
    return product
n = int(input("Enter the value of N: "))
result = c_p_NN(n)
print("Cube prduct of the first",n,"natural numbers is:",result)
