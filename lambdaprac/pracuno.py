
def even_sort(num) :
    even_list = list(filter(lambda x : x % 2 == 0 , num))
    return even_list


def odd_sort(num) :
    return list(filter(lambda x : x %2 != 0 , num))
    
nums = [34,45,6,7,8,9,44,3,2,32,11,1234]


evennumbers = even_sort(nums)
oddnumbers = odd_sort(nums)

print(f"odd numbers {oddnumbers}")