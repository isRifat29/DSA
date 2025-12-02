# print name n times

def print_name(n):
    if n == 0:
        return;
    else:
        print("Rifat")
    n = n - 1
    print_name(n)

# print 1 - N 
def print_numbers(i,n):
    if(i>n):
        return;
    else:
        print(i)
    print_numbers(i+1,n)


#print N - 1
def print_numbers_reverse(n,i):
    if(n<i):
        return;
    else:
        print(n)
    print_numbers_reverse(n-1,i)

print_numbers_reverse(5,1)