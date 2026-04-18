def binary_converter(num):
    if num == 0:
        return '0'
    result = ''
    while num > 0:
        result = str(num % 2) + result
        num = num // 2
    return result

print(binary_converter(10))  # 1010
print(binary_converter(20))  # 10100
print(binary_converter(30))  # 11110
