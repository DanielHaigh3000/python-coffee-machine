MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

def init ():
    """Initialize program"""
    is_machine_on = True

    while is_machine_on:
        # Prompt user
        user_prompt = input("What would you like? (espresso/latte/cappuccino): ").lower()
        if user_prompt == "espresso":
            # Process drink
            process_drink("espresso")
        elif user_prompt == "latte":
            # Process drink
            process_drink("latte")
        elif user_prompt == "cappuccino":
            # Process drink
            process_drink("cappuccino")
        elif user_prompt == "off":
            # Turn off machine
            print("Turning off. Goodbye.")
            is_machine_on = False
        elif user_prompt == "report":
            # Produce machine report
            print_report()
        else:
            print("Invalid input.")

def process_drink(coffee_type):
    """Main machine functionality for processing drinks"""
    # Check resources sufficient
    resources_sufficient = check_resources(MENU[coffee_type]["ingredients"])
    if resources_sufficient:
        # Process coins
        coins_total = process_coins()
        # Check if transaction is successful
        transaction_successful = check_transaction(coins_total, MENU[coffee_type]["cost"])
        if transaction_successful:
            # Make coffee
            make_coffee(coffee_type, MENU[coffee_type]["ingredients"])

def check_resources(drink_ingredients):
    """Return True if sufficient resources"""
    for ingredient, required in drink_ingredients.items():
        if resources.get(ingredient,0) < required:
            print(f"Sorry, there is not enough {ingredient}.")
            return False
    return True

def process_coins():
    """Return total (sum) of inputted coins"""
    print("Please insert coins.")
    total_cents = (
        get_positive_int("How many quarters? ") * 25 +
        get_positive_int("How many dimes? ") * 10 +
        get_positive_int("How many nickels? ") * 5 +
        get_positive_int("How many pennies? ") * 1
    )

    total_dollars = total_cents / 100
    return total_dollars

def get_positive_int(prompt):
    """Helper function for returning positive integer in process_coins"""
    while True:
        user_input = input(prompt)
        try:
            value = int(user_input)
            if value < 0:
                print("Please enter a positive integer (0 or greater).")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a whole number.")

def check_transaction(user_money, coffee_cost):
    """Return True if transaction is successful"""
    # Check if user has inserted enough money to purchase selected drink
    if user_money < coffee_cost:
        print("Sorry, that's not enough money. Money refunded.")
        return False
    elif user_money > coffee_cost:
        # If user has inserted too much money, offer change back
        change_back = user_money - coffee_cost
        print(f"Here is ${change_back:.2f} dollars in change.")

    # If user has inserted enough money, cost of drink gets added to machine as profit
    resources["money"] = resources.get("money",0) + coffee_cost

    return True

def make_coffee(coffee_type, drink_ingredients):
    """Deduct drink ingredients from the machine resources"""
    for ingredient, required in drink_ingredients.items():
        resources[ingredient] = resources.get(ingredient, 0) - required

    print(f"Here is your {coffee_type}. Enjoy!")

def print_report():
    """Print resources report"""
    for key, value in resources.items():
        print(f"{key.capitalize()}: {value}")

# Boot up coffee machine
init()
