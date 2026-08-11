#terminal to be clear
print('\n')
# Menu and Rates
rate_chai = 12
rate_biscut = 5
rate_bunmaska = 35
print("==================================================")
print('MERI CHAI TAPRI BILLING'.center(50))
print('==================================================')
a = input("what you have ordered")
print("sir you have ordered",a)
chai_qnty = int(input("how many cups you have ordered : "))
biscut_qnty = int(input("how many biscut you have ordered : "))
bunmaska_qnty = int(input("how many bun maska you have ordered : "))
total_rate_of_tea = rate_chai*chai_qnty
total_rate_of_biscut=rate_biscut*biscut_qnty
total_rate_of_bunmaska=rate_bunmaska*bunmaska_qnty
grand_total= total_rate_of_tea + total_rate_of_biscut + total_rate_of_bunmaska 
print('\n')
print("sir,your total bill is",  grand_total)
print('Thank you for coming')