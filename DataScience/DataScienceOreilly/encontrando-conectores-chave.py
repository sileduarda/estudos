# Criando dict de usuarios 

users = [
    {"id": 0, "name": "Hero"},
    {"id": 1, "name": "Dunn"},
    {"id": 2, "name": "Sue"},
    {"id": 3, "name": "Chi"},
    {"id": 4, "name": "Thor"},
    {"id": 5, "name": "Clive"},
    {"id": 6, "name": "Hicks"},
    {"id": 7, "name": "Devin"},
    {"id": 8, "name": "Kate"},
    {"id": 9, "name": "Klein"},
]

# Criando lista de amizade
friendships = [
    (0,1),(0,2),(1,2),(1,3),(2,3),(3,4),
    (4,5),(5,6),(5,7),(6,8),(7,8),(8,9)
]

# Criando lista de amigos para cada usuário 
for user in users:
    user["friends"] = []

print(f'A lista de amigos é {user}')

# Adicionando amigos
for i, j in friendships:
    users[i]["friends"].append(users[j]) # adiciona i como amigo de j
    users[j]["friends"].append(users[i]) # adiciona j como amigo de i

print(f'A lista de amigos agora é {user}')

def number_of_friends(user):
    """quantos amigos o usuario tem?"""
    return len(user["friends"])

total_connections = sum(number_of_friends(user) for user in users)

num_users = len(users)
avg_connections = total_connections // num_users


