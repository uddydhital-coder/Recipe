#------Recipe Explorer----


#STEP 1 - Create tuples for recipe details (fixdd- cannot be changed)
pasta =("Pasta Arrabiata", "Italian", 20 "Medium")
biryani =("Chicken Biryani", "Indian", 45 "Hard")
print("Recipe 1", pasta)
print("Name:", pasta[0])
print("Cuisine:", pasta[1])
print("Difficulty:", pasta[-1])

#STEP 2- Nested tuples and slicing 
all_recipes = (pasta, biryani)
print("\n First recipe name:", all_recipes[0][0])
print("Second recipe time", all_recipes[1][2], "mins")
print("Pasta details (sliced):", pasta[1:3])

#STEP 3 - Iterate through a tuple
print("\nPasta Recipe details:")
for detail in pasta:
    print("-", detail)
#STEP 4 - Create sets for ingredients (no duplicates allowed)
pasta_ingredients = {"tomato", "garlic", "olive oil", "chilli", "pasta", "garlic"}
print("\nUpdated pasta ingredients:", pasta_ingredients)

#step 5 - Modify the set 
pasta_ingredients.add("parmesan")
pasta_ingredients.discard("chilli")
print("\nUpdated pasta ingredients:", pasta_ingredients)

#Step 6 - Set operations
all_ingredients = pasta_ingredients.union(biryani_ingredients)
common = pasta_ingredients.intersection(biryani_ingredients)
only_pasta = pasta_ingredients.difference(biryani_ingredients)
unique_to_each = pasta_ingredients.synmetric_difference(biryani_ingredients)

print("\nAll ingredients (union):" all ingredients)
print("Common ingredients(intersection):", common)
print("Only in Pasta (difference)"only_pasta)
print("Not shared(sym. difference):" unique_to_each)
