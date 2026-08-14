import requests

# Fetch Products from API
def fetch_products():
    url = "https://fakestoreapi.com/products?limit=5"
    response = requests.get(url)
    return response.json()

# Create Empty Shopping List
def create_shopping_list():
    return []

shopping_list = create_shopping_list()


# Add Item
def add_item(shopping_list, item):
    shopping_list.append(item)
    print(item, "added to  list")


# Remove Item
def remove_item(shopping_list, item):
    if item in shopping_list:
        shopping_list.remove(item)
        print(item, "removed from  list")
    else:
        print("Item not found")


# Display List
def display_list(shopping_list):
    print("\nShopping List:")
    if len(shopping_list) == 0:
        print("List is empty")
    else:
        for item in shopping_list:
            print("-", item)


products = fetch_products()

while True:

    print("\n1. Add Item")
    print("2. Remove Item")
    print("3. Display Shopping List")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    match choice:

        case 1:
            print("\nProducts:")

            for i in range(5):
              print( i+1,products[i]["title"])

            num = int(input("Enter product number: "))

            if num >= 1 and num <= 5:
              add_item(shopping_list, products[num - 1]["title"])
              print("Item added")
            else:
              print("Invalid product number")

        case 2:
            item = input("Enter item to remove: ")
            remove_item(shopping_list, item)


        case 3:
            display_list(shopping_list)


        case 4:
            print("Exit")
            break


        case _:
            print("Invalid choice")    