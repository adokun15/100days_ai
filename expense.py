import json

#File Creation and Writing
with open('expenses.txt', 'w') as file:
    file.write('Data: 800 \n')
    file.write('Food: 900 \n')
    file.write('Tfare: 900 \n')

#File Reading
with open('expenses.txt', 'r') as file:
    content = file.read()
    print(content)


#FIle appending
with open('expenses.txt', 'a') as file:
    file.write('Electricity: 1990')
    
#File Saved as Json
with open('expense.json' , 'w') as file:
    x = [
        {
        "name": "Transport",
        "price": 900,
        },
        {
        "name": "Food",
        "price": 500,
        },
        {
        "name": "Data",
        "price": 800,
        },
        ]
   #Convert to json
   # y = json.dump(x)
   # Write to a file;
   # file.write(y)
    json.dump(x, file, indent=4)

 
with open('expense.json', 'r') as file:
    #content = file.read()
    exp = json.load(file)
    total = 0
    for e in exp:
        total += e['price']
        print("{0} cost {1}".format(e["name"], e["price"]))
    print("The total expense cost NGN{0}".format(total))