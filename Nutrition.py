# Takes the input of foods consumed and outputs dictionary with food group summaries, nutrient summaries, and total calories
# input lowercase
# ingredients raw

# 32 almonds in a handful
# 12 walnut halves in a handful
# 1.75 cups in a can of beans, .8725 half
# 4 cups in a bag of broc
# 6 cups of spinach in a bag
# 1.5 cups of soy milk in a mug filled to the handle

from pprint import pprint

food_dictionary = {}

vegetables = ["bell pepper", "carrot", "baby carrot", "mushroom", "spinach", "broccoli", "onion"]
meat = ["tofu", "beans", "tempeh"]
fruit = ["apple", "banana", "blueberries", "strawberries", "raspberries", "grape", "peach"]
dairy = ["soy milk"]
carbohydrates = ["oats", "sweet potato", "potato"]

number = ["apple", "banana", "strawberries", "raspberries", "carrot", "baby carrot", "bell pepper", "sweet potato", "potato", "grape", "peach", "onion"]
cups = ["oats", "blueberries", "soy milk", "spinach", "beans", "mushroom", "broccoli"]
blocks = ["tofu", "tempeh"]
tablespoons = ["olive oil"]
nuts = ["almonds", "walnuts"]

ends_in_s = ["oats", "beans", "almonds", "walnuts", "blueberries", "strawberries", "raspberries"]
weird_plural = ["sweet potato", "potato", "peach"]

database = vegetables + meat + fruit + dairy + carbohydrates + nuts + ["olive oil"]

def amount_question(food):
    if food in number:
        return "How many?"
    if food in cups:
        return "How many cups?"
    if food in blocks:
        return "How many blocks?"
    if food in tablespoons:
        return "How many tablespoons?"
    if food in nuts:
        return "How many handfuls?"
    
print("Welcome! What was one thing you ate today?")
print("(For example: apple)")
response = input()

while response != "no" and response != "nothing":
    if response[-1] == "s" and response not in ends_in_s:
        response = response[:-1]
    if response[-1:-2] == "es" and response in weird_plural:
        response = response[:-2]
    if response not in database:
        print("This program does not recognize that item. It will not be accounted for in the report.")
        print("")
        print("Anything else?")
        response = input()
        continue
    print(amount_question(response))
    amount = input()
    food_dictionary[response] = float(amount)
    print("Anything else?")
    response = input()
    
servingsize_protein_fiber_calories = {"bell pepper" : [1, 1, 2.5, 35],
                "carrot" : [2, 1.2, 3.4, 50],
                "baby carrot" : [13, 0.8, 3.4, 50],
                "spinach" : [2, 1.7, 1.3, 14],
                "broccoli" : [1, 2.5, 2.4, 31],
                "mushroom" : [1, 2.2, 0.7, 15],
                "beans" : [0.5, 7, 7, 120],
                "tofu" : [0.25, 8, 1.5, 101],
                "apple" : [1, 0.5, 4.4, 95],
                "banana" : [1, 1.3, 3.1, 105],
                "strawberries" : [8, 1, 2.9, 46],
                "raspberries" : [36, 1.5, 8, 64],
                "blueberries" : [1, 1.0, 3.6, 84],
                "grape" : [16, 1.1, 1.4, 104],
                "peach" : [1, 1.4, 2.3, 58],
                "soy milk" : [1, 8, 2, 80],
                "oats" : [0.5, 5, 4, 150],
                "sweet potato" : [1, 2.0, 3.9, 106],
                "potato" : [1, 3.0, 2.5, 110],
                "almonds" : [1, 8.3, 4.9, 230],
                "walnuts" : [1, 2.6, 1.4, 160],
                "tempeh" : [0.5, 22.5, 7.5, 187.5],
                "onion" : [1, 1.2, 1.9, 44],
                "olive oil" : [1, 0, 0, 120]}


                
serving_summary = {"Servings of vegetables" : 0,
                "Servings of 'meat'" : 0,
                "Servings of fruit" : 0,
                "Servings of 'dairy'" : 0,
                "Servings of carbohydrates" : 0,
                "Servings of nuts" : 0}
nutrients_summary = {"Grams protein" : 0,
                     "Grams fiber" : 0}

total_calories = 0

caloric_breakdown = {}

def servings(f):
    return round((food_dictionary[f] / servingsize_protein_fiber_calories[f][0]), 1)

for food in food_dictionary:
    if food in vegetables:
        serving_summary["Servings of vegetables"] += servings(food)
    if food in meat:
        serving_summary["Servings of 'meat'"] += servings(food)
    if food in fruit:
        serving_summary["Servings of fruit"] += servings(food)
    if food in dairy:
        serving_summary["Servings of 'dairy'"] += servings(food)
    if food in carbohydrates:
        serving_summary["Servings of carbohydrates"] += servings(food)
    if food in nuts:
        serving_summary["Servings of nuts"] += servings(food)

    nutrients_summary["Grams protein"] += round((servingsize_protein_fiber_calories[food][1] * servings(food)), 1)
    nutrients_summary["Grams fiber"] += round((servingsize_protein_fiber_calories[food][2] * servings(food)), 1)
    
    total_calories += round(servingsize_protein_fiber_calories[food][3] * servings(food), 1)
    
    caloric_breakdown[food] = round((servingsize_protein_fiber_calories[food][3] * servings(food)), 1)
    
print("Here is your summary:")
print("")
pprint(serving_summary)
print("")
pprint(nutrients_summary)
print("")
print("Total calories: " + str(total_calories))
print("")
  
print("would you like to view the caloric breakdown?")
answer = input()
if answer != "no":
    pprint(caloric_breakdown)