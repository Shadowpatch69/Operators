total_products = 20
total_boxes = 4
products_per_box = 5

product = 1  # start with product number 1

for box in range(1, total_boxes + 1):
    print(f"--- Box {box} ---")
    for i in range(products_per_box):
        print(f"Robot arm picks product {product} and places it in Box {box}")
        product += 1

print("All 20 products are arranged!")

