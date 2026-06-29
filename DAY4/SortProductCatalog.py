products={"Laptop":800,"Mobile":400,"TV":600,"Headphones":100}
choice=input("Key/Price")
def get_value(item):    #item function:item[1]  it will access the values 
    return item[1]

if choice=="Key":
    sorted_dic=dict(sorted(products.item()))
    print("Sorted Dictionary: ",sorted_dic)
elif choice=="PRICE":
    sorted_dic=dict(sorted(products.item(),key=get_value))
    print(sorted_dic)
else:
    print("Invalid Choice")
    
    
    

    

