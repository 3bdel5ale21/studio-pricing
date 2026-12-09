prices = {"logo": 2000, "post": 300, "brand": 8000}

def get_price(service):
    return prices[service]

print(get_price("logo"))