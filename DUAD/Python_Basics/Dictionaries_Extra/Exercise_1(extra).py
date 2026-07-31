result = {}
result_one = 0
result_two = 0
result_three = 0
result_four = 0

sales = [
	{
		'date': '27/02/23',
		'customer_email': 'joe@gmail.com',
		'items': [
			{
				'name': 'Lava Lamp',
				'upc': 'ITEM-453',
				'unit_price': 65.76,
			},
			{
				'name': 'Iron',
				'upc': 'ITEM-324',
				'unit_price': 32.45,
			},
			{
				'name': 'Basketball',
				'upc': 'ITEM-432',
				'unit_price': 12.54,
			},
		],
	},
	{
		'date': '27/02/23',
		'customer_email': 'david@gmail.com',
		'items': [
			{
				'name': 'Lava Lamp',
				'upc': 'ITEM-453',
				'unit_price': 65.76,
			},
			{
				'name': 'Key Holder',
				'upc': 'ITEM-23',
				'unit_price': 5.42,
			},
		],
	},
	{
		'date': '26/02/23',
		'customer_email': 'amanda@gmail.com',
		'items': [
			{
				'name': 'Key Holder',
				'upc': 'ITEM-23',
				'unit_price': 3.42,
			},
			{
				'name': 'Basketball',
				'upc': 'ITEM-432',
				'unit_price': 17.54,
			},
		],
	},
]

for sale in sales:
    for item in sale["items"]:
        upc = item["upc"]
        price = item["unit_price"]

        if upc == 'ITEM-453': 
            result_one = result_one + price

        elif upc == 'ITEM-324':
            result_two = result_two + price
        
        elif upc == 'ITEM-432':
            result_three = result_three + price

        elif upc == 'ITEM-23':
            result_four = result_four + price

result['ITEM-453'] = result_one
result['ITEM-324'] = result_two
result['ITEM-432'] = result_three
result['ITEM-23'] = result_four

print(result)