#----------- recipe explorer------------

#step 1: create tuples for recipe details (fixed and cannot change it)
pasta = ("Cheesy Pasta", "Italian",20, "Medium")
biryani = ("Chicken biryani", "Indian", 45, "Hard")
print("Recipe 1: ", pasta )
print("Name: ", pasta[0])
print("cuisine: ",pasta[1])
print("difficulty: ", pasta[-1])

#Step 2 - nesting tuples and slicing
all_recipes = (pasta, biryani)
print("\nFirst recipe name: ", all_recipes[0] [0])
print("Second recipe time: ", all_recipes[1] [2], "mins")
print("Pasta details (sliced): ", pasta[1:3])

#part 3 - interate through a tuple
print("\npasta recipe details: ")
for detail in pasta:
    print(" -", detail)

#step 4- create sets for ingrediants (no duplicates allowed)
pasta_ingredients = {"tomato", "garlic", "olive oil","chili", "pasta", "garlic"}
biryani_ingredients = {"rice", "chicken", "garlic", "onions", "tomato","spices"}
print("\n pasta ingredients: ", pasta_ingredients)
print("biryani ingrediants", biryani_ingredients)
print("total pasta ingredients: ", len(pasta_ingredients))

#step5: modify the set
pasta_ingredients.add("sauce")
pasta_ingredients.discard("chili")
print("\n Updated pasta ingredients")

#step 6: set operations
all_ingredients = biryani_ingredients.union(pasta_ingredients)
common_ingredients = biryani_ingredients.intersection(pasta_ingredients)
only_pasta = pasta_ingredients.difference(biryani_ingredients)
unique_to_each = pasta_ingredients.symmetric_difference(biryani_ingredients)

print("\n all ingredients (union): ", all_ingredients)
print("common ingredients: (intersections): ", common_ingredients)
print("only in pasta: (difference): ", only_pasta)
print("not shared (symmetric difference): ", unique_to_each)