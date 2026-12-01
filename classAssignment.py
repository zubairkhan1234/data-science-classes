# A shop want to calculate the bill for a customer

#product price
#quanity
# maybe discount

# what do we need to calculate

#sub total
#discount
# final bill



class Shop:

    def __init__(self, price, quantity, discount=0):
        self.price = price
        self.quantity = quantity
        self.discount = discount

    def calculate_subtotal(self):
        return self.price * self.quantity

    def calculate_discount(self):
        subtotal = self.calculate_subtotal()
        return subtotal * self.discount / 100

    def calculate_final_bill(self):
        subtotal = self.calculate_subtotal()
        discount_amount = self.calculate_discount()

        return subtotal - discount_amount

    def display_bill(self):
        print("\n========== SHOP BILL ==========")
        print(f"Product Price: Rs. {self.price:.2f}")
        print(f"Quantity: {self.quantity}")
        print(f"Subtotal: Rs. {self.calculate_subtotal():.2f}")
        print(f"Discount: {self.discount}%")
        print(f"Discount Amount: Rs. {self.calculate_discount():.2f}")
        print("--------------------------------")
        print(f"Final Bill: Rs. {self.calculate_final_bill():.2f}")
        print("================================")


# Taking input from customer

price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))
discount = float(input("Enter discount (%) or 0: "))


# Creating object

customer = Shop(price, quantity, discount)


# Displaying bill

customer.display_bill()




#========================================

# KE charges electricity according to units consumed
# first 100 units -> Rs. 20/units
# Next 100 units -> Rs. 25/units
# Above 200 units -> Rs. 30/unit
#250 unit consumption. calculate the bil


class ElectricityBill:
    def __init__(self, units_consumed):
        self.units_consumed = units_consumed
        self.total = 0

    def calculate_bill(self):

        if self.units_consumed <= 100:
            
            self.total = self.units_consumed * 20
        elif self.units_consumed > 100 and self.units_consumed <= 200:
            self.total = 100 * 20 + ( self.units_consumed - 100 ) * 25
        else:
            self.total = 100 * 20 + 100 * 25 + (self.units_consumed - 200) * 30

        return self.total


bill = ElectricityBill(250)

tototal = bill.calculate_bill()



# The correct password is python123.
# User gets a maximum of 3 attempts.
# If correct → Login successful.
# If all attempts fail → Account locked.



class UserPassword:
    dbpassword = "python123"
    attemptedAllowed = 3
    

    def __init__(self, password=""):
        self.password = password
        self.attempted = 0
        self.isAllAttempted = False

    def match(self, password):

        if self.attempted < self.attemptedAllowed :
            self.attempted += 1

            if self.attempted == self.attemptedAllowed:
                self.isAllAttempted = True
            
            return self.dbpassword == password
        else:
            self.isAllAttempted = True
            return False
            


userPassword = UserPassword()

while(userPassword.isAllAttempted == False):
    p = input('Enter Your password')
    result = userPassword.match(p)
    if result:
        print("Login successful")
        break   
    elif userPassword.isAllAttempted:
        print("Account locked")
    else:
        print("Incorrect password")
print(result)





# Mobile Load & Package Purchase
# A user has Rs. 1200 balance in their mobile account.
# Available packages:
#   Daily   -> Rs. 50   (1 GB)
#   Weekly  -> Rs. 300  (10 GB)
#   Monthly -> Rs. 1000 (50 GB)
# Rules:
# User selects a package by entering D, W or M (case-insensitive)
# If the input is invalid -> show "Invalid package" and ask again (max 3 tries)
# If balance is insufficient -> show how much more money is needed
# Rs. 15 tax is added on every package purchase
# Show remaining balance and total GB purchased






# Parking Plaza Fee
# A mall parking charges according to vehicle type and hours parked.
# Bike -> Rs. 30 for first 2 hours, then Rs. 20/hour
# Car  -> Rs. 100 for first 2 hours, then Rs. 50/hour
# Rules:
# User enters vehicle type, entry hour and exit hour (24-hour format, 0-23)
# Exit hour must be after entry hour
# Any partial hour counts as a full hour (entry 10:15, exit 12:05 -> 2 hours)
# If parked more than 10 hours -> flat daily rate (Bike Rs. 200, Car Rs. 600)
# Show the total hours and the fee





# Train Ticket Booking
# A train has 20 seats. Seats 1-5 are Business (Rs. 4000), 6-20 are Economy (Rs. 2000)
# Rules:
# Passengers keep booking until the user types "done" or the train is full
# A seat that is already booked cannot be booked again
# Seat number must be between 1 and 20
# Children (age < 12) get 50% off, senior citizens (age >= 60) get 30% off
# At the end, show: booked seats, available seats, total revenue






# Salary Slip with Tax Slabs
# An employee enters monthly basic salary.
# Allowances: House Rent = 45% of basic, Medical = 10% of basic
# Gross Salary = basic + allowances
# Annual income tax (based on yearly gross):
#   Up to 600,000            -> 0%
#   600,001 - 1,200,000      -> 5% of amount above 600,000
#   1,200,001 - 2,400,000    -> Rs. 30,000 + 15% of amount above 1,200,000
#   Above 2,400,000          -> Rs. 210,000 + 25% of amount above 2,400,000
# Show: gross monthly salary, monthly tax, net monthly salary