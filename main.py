product = {
    "jeans": {
        "bootcut": {
            "navy": {"price": 19000, "stock": 17},
            "blue": {"price": 19000, "stock": 12},
            "black": {"price": 19000, "stock": 13}
        },
        "flared": {
            "navy": {"price": 19000, "stock": 17},
            "blue": {"price": 19000, "stock": 12},
            "black": {"price": 19000, "stock": 13}
        },
        "straight leg": {
            "navy": {"price": 19000, "stock": 17},
            "blue": {"price": 19000, "stock": 12},
            "black": {"price": 19000, "stock": 13}
        }
    },
    "boots": {
        "long heel leather": {
            "black": {"price": 19000, "stock": 17},
            "blue": {"price": 19000, "stock": 12},
            "brown": {"price": 19000, "stock": 13}
        },
        "long heel suede": {
            "black": {"price": 16000, "stock": 21},
            "brown": {"price": 27000, "stock": 23}
        },
        "long flat leather": {
            "black": {"price": 32000, "stock": 17},
            "brown": {"price": 31000, "stock": 19}
        },
        "short heel leather": {
            "black": {"price": 19000, "stock": 17},
            "blue": {"price": 19000, "stock": 12}
        },
        "short flat suede": {
            "black": {"price": 28000, "stock": 18},
            "brown": {"price": 32000, "stock": 19}
        }
    },
    "v-neck": {
        "black": {"price": 2670, "stock": 27},
        "red": {"price": 2670, "stock": 22},
        "burgundy": {"price": 7780, "stock": 17},
        "beige": {"price": 3890, "stock": 14},
        "navy": {"price": 2670, "stock": 13}
    },
    "skirt": {
        "depop": {"price": 2670, "stock": 27},
        "true religion": {"price": 2670, "stock": 22},
        "miss sixty": {"price": 7780, "stock": 17},
        "ed hardy": {"price": 3890, "stock": 14},
        "guess": {"price": 2670, "stock": 13}
    },
    "handbag": {
        "chloe black": {"price": 267000, "stock": 27},
        "chloe pink": {"price": 267000, "stock": 22},
        "miuMiu burgundy": {"price": 267000, "stock": 22},
        "chanel black": {"price": 325600, "stock": 21},
        "prada brown": {"price": 229000, "stock": 13}
    },
    "ballet flats": {
        "golden": {"price": 28000, "stock": 23},
        "black": {"price": 16500, "stock": 30},
        "burgundy": {"price": 17000, "stock": 14},
        "white": {"price": 18200, "stock": 25}
    },
    "sneakers": {
        "adidas burgundy": {"price": 45000, "stock": 21},
        "adidas pink": {"price": 34000, "stock": 23},
        "isabel marant white": {"price": 45000, "stock": 17},
        "isabel marant red": {"price": 53000, "stock": 15}
    },
    "sunglasses": {
        "chanel": {"price": 118000, "stock": 33},
        "dolce gabbana": {"price": 78000, "stock": 37890},
        "rayban": {"price": 65000, "stock": 28}
    }
}



print("Welcome to our 00s outlet! Here are products aviable!")
print()
for i in product.keys():
  print(i, end = "  |  ")

print("\n")

grandtotal = 0
check = []
def number(choice):
  price = choice["price"]
  stock = choice["stock"]
  try:
    amount = int(input(f"How many would you like?  "))
    if amount > stock: # Use an IF here, not an except
      print(f"We don't have that much! Only {stock} left.")
      return number(choice)
  except ValueError:
    print("Please enter a number")
    return number(choice)
  totalprice = price * amount
  choice["stock"]-=amount
  global grandtotal 
  grandtotal+=totalprice
  check.append(f"\t| price: {price} AMD\t|  quantity: {amount}\t|   totalprice:  {totalprice} \n ")

current = product
def choose(current):
  choice = input(f"Choose option: ").lower()
  print("\n")
  if choice in current:
    if "price" in current[choice]:
      print(f"Price: {current[choice]['price']} AMD")
      number(current[choice])
      hello()
    elif choice in current:
      check.append(choice)
      for i in current[choice].keys():
        print(i, end = "  |  ")
      print("\n")
      choose(current[choice]) # CGDUWYGEBW
    else:
      print("Try again")
      choose(current)
  else:
    print("Try again")
    choose(current)




def hello():
  ans = str (input("Would you like to buy anything from our store?  ").lower())
  if ans and ans[0]=="y": #we add "if ans" so if someone just pushs enter, no error
    choose(current)
  elif ans and ans[0]=="n":
    print("Have a good day!")
  else:
    print("Try again, please")
    hello()

hello()
print("\n")
print("Total check", "\n")
for i in check:
  print(i, end = " ")
print(f"Totoal price:\t|{grandtotal}")

