# def price_calculator(price, discount=0.10, tax= 0.13):
#     price_after_discount = price - price * discount
#     price_after_tax = price_after_discount + price_after_discount * tax
#     total_price = price_after_tax

#     return total_price, discount, tax

# price =  float(input("Enter the price to calculate: "))
# result = price_calculator(price)

# print(f"Total price after {result[1]*100}% disocunt and {result[2]*100}% tax is {result[0]}")

# def price_calculator_pro(price, discount : int = 0, tax : int=0):
#     price_after_discount = price - price * (discount / 100)
#     price_after_tax = price_after_discount + price_after_discount * (tax / 100)
#     total_price = price_after_tax

#     print(f"Total price after {discount}% disocunt and {tax}% tax is {total_price}")


# input_price = input("Enter the price: ")
# input_discount = input("Enter the discount in %: ")
# if input_discount == None:
#     input_discount = 0

# tax = input("Enter the tax in %: ")
# if tax == None:
#     tax = 0

# price_calculator_pro(input_price, int(input_discount), int(tax))



