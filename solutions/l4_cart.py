def add_to_cart(item, cart=None):
    """Add an item to the cart and return the cart. Starts a new cart if there isn't one."""
    if cart is None:
        cart = []
    cart.append(item)
    return cart
