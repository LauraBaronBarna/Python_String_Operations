# %%
planets = [
    'Mercury',
    'Venus',
    'Earth',
    'Mars',
    'Jupiter',
    'Saturn',
    'Uranus',
    'Neptune',
    'Pluto'
]

# %%
print(planets[1])

# %%
planets.index('Venus')

# %% [markdown]
# Loop through a list

# %%
magicians = ['alice', 'david','carolina']

for i in magicians:
    print(i)

# %%
friends = ['Hamlet', 'Otello', 'Macbeth', 'Romeo']

for i in friends:
    print(f"{i.title()}, hello!")
    print(f"I can't wait to see your next trick! {i}")

# %%
for value in range(1,6):
    print(value)

# %%


# %%
numbers = list(range(1,6))
print (numbers)

# %%
squares = []
for value in range(1,6):
    number = value ** 2
    squares.append(number)
    print(f"Number {value} is squared to: {squares}")
    

# %%
players = ['charles', 'martina','michael']
print(players[0:1])


