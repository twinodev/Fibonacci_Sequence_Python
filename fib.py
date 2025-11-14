def fib(n):
    def fib_iterative(n):
        a, b = 0, 1

        for i in range(n):
            a, b = b, a + b

        return a

    def fib_recursive(n):
       a, b = 0, 1
       if n==0:
           return 0
       elif n==1:
           return 1
       else:
           return fib_recursive(n-1) + fib_recursive(n-2)

    print(fib_iterative(n))

    print(fib_recursive(n))

fib(50)
