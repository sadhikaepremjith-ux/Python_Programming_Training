# Method overriding: Using same variable use it in different classes
#for INHERITANCE

class VisaCard:
    def __init__(self, holder_name, card_number):
        self.holder_name = holder_name
        self.card_number = card_number

    def display_details(self):
        print(self.holder_name)
        print(self.card_number)

    def compute_rewards(self, amount):
        reward = amount * 0.01
        print("The reward for VISA is:", reward)


class HPVisaCard(VisaCard):
    def compute_rewards(self, amount, purchase_type):
        reward = amount * 0.01
        if purchase_type == "Fuel":
            reward += 10
        print("Reward for HPVISACARD is:", reward)


# input
card_type = input("Enter VISA/HPVISA: ").strip()
if card_type not in ["VISA", "HPVISA"]:
    print("INVALID CARD TYPE")
else:
    holder_name = input("Enter the name: ").strip()
    card_number = input("Enter the card number: ").strip()
    amount = float(input("Enter the amount: "))

    if card_type == "VISA":
        card = VisaCard(holder_name, card_number)
        card.display_details()
        card.compute_rewards(amount)
    else:
        purchase_type = input("Enter the purchase type: ").strip()
        card = HPVisaCard(holder_name, card_number)
        card.display_details()
        card.compute_rewards(amount, purchase_type)