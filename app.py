import json
prices = {"logo": 2000, "post": 300, "brand": 8000}

def get_price(service):
    return prices[service]

clients = [
    {"name": "omar", "service": "logo", "status": True},
    {"name": "ahmed", "service": "post", "status": False},
    {"name": "ali", "service": "brand", "status": True},
]
total = 0
for client in clients:
    price = get_price(client["service"])
    print(f"{client['name']}: {price} EGP")
    total += price
print(f"Total: {total} EGP")
def send_reminder(name, amount):
    print(f" hi {name}, please complete the payment: {amount} EGP")
for client in clients:
    if client["status"] == False:
        send_reminder(client["name"], get_price(client["service"]))
unpaid = []
for client in clients:
    if client["status"] == False:
        unpaid.append(client)
print(unpaid)
with open("unpaid.json", "w") as file:
    json.dump(unpaid, file)