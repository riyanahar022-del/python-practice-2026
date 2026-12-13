num = 153
original = num

# Count digits
temp = num
digits = 0

while temp > 0:
    digits += 1
    temp = temp // 10

# Calculate Armstrong sum
temp = num
total = 0

while temp > 0:
    digit = temp % 10
    total += digit ** digits
    temp = temp // 10

# Check result
if total == original:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")