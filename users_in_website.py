users={
    'dhakal':{
        'first_name':'nabin',
        'last_name':'dhakal',
        'location':'baglung',
    },
    'kohli':{
        'first_name':'Virat',
        'last_name':'Kohli',
         'location':'india',
    },
}
for sur_name,details in users.items():
    print("username"+sur_name)
    print("Full name "+details['first_name']+" "+details['last_name'])
    print("Location "+details['location'])