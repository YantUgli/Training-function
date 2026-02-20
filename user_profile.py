def buildProfile(first, last, **user_info):
    user_info['first_name'] = first
    user_info['last_name'] = last
    return user_info

user_profile = buildProfile(
    'bryant',
    'nanur',
    location = 'bogor',
    age = 20,
    hobby = 'main game'
)

print(user_profile)
