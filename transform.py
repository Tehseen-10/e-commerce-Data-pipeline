def split_data(products):
    valid = []
    invalid = []

    for product in products:
        if product["price"] <= 0:
            invalid.append((product["id"], "Invalid price"))
        elif not product["title"]:
            invalid.append((product["id"], "Missing title"))
        else:
            valid.append((product["id"], product["title"], product["price"]))

    return valid, invalid