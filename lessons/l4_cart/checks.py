CHECKS = [
    ("add_to_cart", ("apple",), ["apple"]),
    ("add_to_cart", ("bread",), ["bread"]),
    ("add_to_cart", ("milk", ["eggs"]), ["eggs", "milk"]),
]
