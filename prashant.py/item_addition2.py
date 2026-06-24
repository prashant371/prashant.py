n = int(input("Enter the number of items to add : "))

def myitem(list_size,item_list=None):
    if item_list == None:
        print("No item list provided, creating a new one.")
        item_list= []
        for i in range(list_size):  # Example: Allow adding 3 items
            print("Enter the item to add:")
            item =(input())
            item_list.append(item)
    return item_list

b=myitem(n)
print("The item list is:", b)