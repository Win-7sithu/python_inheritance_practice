#Takes a list of numbers and returns only the even numbers



def even_num(lst):
    for num in lst:
        if num % 2 == 0:
            print(num)
        else:
            pass

num_list = [1,2,3,4,5,6,7,8,9,10]
even_num(num_list)
#     return num if num % 2 == 0 else pass for num in lst
    # for num in lst:
    #     return num if num % 2 == 0 else 0
#
# print(even_num(lst))

# for num in lst:
#     if num % 2 == 0:
#         print(num)
#     else:
#         pass

def lst_even_num(lst):
    return [num for num in lst if num % 2 ==0]

print(lst_even_num(num_list))

#Takes a string and counts how many vowels (a,e,i,o,u) it contains

def count_vowels(words):
    vowels = ['a','e','i','o','u']
    count = 0
    for char in words.lower():
        if char in vowels:
            count += 1
    return count

x = "Now I am in Thailand"
print(count_vowels(x)) 

y = 'Apple'
print(count_vowels(y))

