#Homework
def fizzbuzz_check(num):
    if num % 3 == 0 & num % 5 == 0:
        return "fizzbuzz"
    elif num % 3 == 0:
        return "fizz"
    elif num % 5 == 0:
        return "buzz"
    else:
        return num
    
for num in range (1, 101):
    result = fizzbuzz_check(num)
    print(result)
