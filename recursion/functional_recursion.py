# reverse an array using recursion
#[1,2,3,4,2] -> original 
#[2,4,3,2,1] -> reversed

array_one = [1,2,3,4,2]

def reverse_array(i, arr, n):
    if i >= n/2 : return
    arr[i],arr[n-i-1] = arr[n-i-1], arr[i]
    return reverse_array(i+1,arr,n)

reverse_array(0,array_one,len(array_one))

#print(array_one)

#check if the string is palindrome
# MADAM
str_one = "MADAM"

def check_palindrome(i,str,n):
    if(i>= n/2):
        return True;
    if(str[i]!=str[n-i-1]):
        return False
    return check_palindrome(i+1,str,n)
check_palindrome(0,str_one,len(str_one))



