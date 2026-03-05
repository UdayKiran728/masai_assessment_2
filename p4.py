def calculate_ticket_price(age, is_student):
    """
    Calculate movie ticket price based on age and student status.
    
    Child (under 18) student: $5
    Child non-student: $7
    Adult (18+) student: $8
    Adult non-student: $10
    """
    if age < 18:  # Child
        if is_student:
            return 5
        else:
            return 7
    else:  # Adult (18+)
        if is_student:
            return 8
        else:
            return 10


# Test with age = 15, is_student = True
age = 15
is_student = True
price = calculate_ticket_price(age, is_student)

print(f"Age: {age}")
print(f"Student: {is_student}")
print(f"Ticket Price: ${price}")
