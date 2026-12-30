
member_name = "V JADEJA"
age = 21
monthly_fee = 1499.50
plan = "Monthly"
is_active = True
locker_number = None

print("member_name:", member_name, type(member_name))
print("age:", age, type(age))
print("monthly_fee:", monthly_fee, type(monthly_fee))
print("plan:", plan, type(plan))
print("is_active:", is_active, type(is_active))
print("locker_number:", locker_number, type(locker_number))


# Constant
JOINING_FEE = 500

# Multiple assignment
trainer_name, trainer_shift = "xyz", "Morning"

# Chained assignment
visits_week1 = visits_week2 = 0

# Print details
print("JOINING_FEE:", JOINING_FEE)
print("trainer_name:", trainer_name)
print("trainer_shift:", trainer_shift)
print("visits_week1:", visits_week1)
print("visits_week2:", visits_week2)


# Dynamic Typing
locker_number = 14
print("locker_number:", locker_number, type(locker_number))

locker_number = "L-14"
print("locker_number:", locker_number, type(locker_number))

member_name = "K Gosai"
age = 22
monthly_fee = 999.50
plan = "Quarterly"
is_active = False
locker_number = None
print("member_name:", member_name, type(member_name))
print("age:", age, type(age))
print("monthly_fee:", monthly_fee, type(monthly_fee))
print("plan:", plan, type(plan))
print("is_active:", is_active, type(is_active))
print("locker_number:", locker_number, type(locker_number))

# OUTPUT 1 - V JADEJA
# member_name: V JADEJA <class 'str'>
# age: 21 <class 'int'>
# monthly_fee: 1499.5 <class 'float'>
# plan: Monthly <class 'str'>
# is_active: True <class 'bool'>
# locker_number: None <class 'NoneType'>
# JOINING_FEE: 500
# trainer_name: xyz
# trainer_shift: Morning
# visits_week1: 0
# visits_week2: 0
# locker_number: 14 <class 'int'>
# locker_number: L-14 <class 'str'>

# OUTPUT 2 - K GOSAI
# member_name: K Gosai <class 'str'>
# age: 22 <class 'int'>
# monthly_fee: 999.5 <class 'float'>
# plan: Quarterly <class 'str'>
# is_active: False <class 'bool'>
# locker_number: None <class 'NoneType'>