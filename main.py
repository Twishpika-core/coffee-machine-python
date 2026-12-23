from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

menu = Menu()
money_machine = MoneyMachine()
coffee_maker = CoffeeMaker()

while True:
    option = input("What would you like? (espresso/latte/cappuccino): ").lower()

    if option == "off":
        break

    if option == "report":
        money_machine.report()
        coffee_maker.report()
        continue

    drink = menu.find_drink(option)

    if drink is not None:
        if coffee_maker.is_resource_sufficient(drink):
            if money_machine.make_payment(drink.cost):
                coffee_maker.make_coffee(drink)
    else:
        print("Invalid choice. Please try again.")
