def power_two(num):
     for i in range(num+1):
         if num == 2 ** i:
             print(f"True, {i}")
             break
     else:
         print('False')


power_two(8)
power_two(3)
power_two(16)
power_two(2)
power_two(0)
power_two(-8)

def power_gpt_two(num):
    if num <= 0:
        return False
    while num % 2 == 0:
        num //= 2
    return num == 1

print(power_gpt_two(1))
print(power_gpt_two(2))
print(power_gpt_two(3))
print(power_gpt_two(8))
print(power_gpt_two(0))
print(power_gpt_two(-6))
print(power_gpt_two(10))
print(power_gpt_two(16))
print(power_gpt_two(-8))

def binary_powertwo(num):
    return num >= 0 and (num & num-1) == 0
print(binary_powertwo(2))