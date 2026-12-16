CHECKS = [
    ("count_votes", (["pizza", "tacos", "pizza"],), {"pizza": 2, "tacos": 1}),
    ("count_votes", (["Pizza", "pizza ", "PIZZA"],), {"pizza": 3}),
    ("count_votes", (["tacos", "", "  "],), {"tacos": 1}),
    ("count_votes", ([],), {}),
]
