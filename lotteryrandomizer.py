import random

ticket_numbers = random.sample(range(1000, 10000), 100)

tickets = {}

for i in range(100):
    tickets[f"Ticket {i+1}"] = ticket_numbers[i]

winners = random.sample(ticket_numbers, 3)

prizes = {
    winners[0]: "₹1,00,000",
    winners[1]: "₹50,000",
    winners[2]: "₹10,000"
}
print(prizes)