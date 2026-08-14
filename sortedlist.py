import requests

# Fetch products from API
url = "https://fakestoreapi.com/products?limit=5"
response = requests.get(url)
products = response.json()

# Sort products by rating (highest to lowest)
sorted_products = sorted(products, key=lambda product: product["rating"]["rate"], reverse=True)


# def get_rating(product):
#     return product["rating"]["rate"]

# # Sort products
# sorted_products = sorted(products, key=get_rating, reverse=True)

# Display sorted products
print("Products Sorted by Rating:\n",sorted_products)


for product in sorted_products:
    print("Title :", product["title"])
    print("Rating:", product["rating"]["rate"])