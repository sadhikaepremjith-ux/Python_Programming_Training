products=input("enter the list of product IDs:").split()
all_ids=set(products)
duplicates=set()

#find duplicates
for id in products:
    if products.count(id)>1:
        duplicates.add(id)
lost_ids=all_ids-duplicates
print("Lost Product IDs:",lost_ids)