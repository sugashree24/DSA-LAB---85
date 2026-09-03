def recursive(n):
    if n<= 1:
        return n
    else:
        return(recursive(n-1)+recursive(n-2))
n_terms =10
if n_terms<= 0:
    print("Inavlid input! Please input a positive value")
else:
    print("Fibonacci series:")
    for i in range (n_terms):
        print(recursive(i))
            
