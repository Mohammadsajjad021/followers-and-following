import json

# Load following
with open("following.json") as f:
    following_data = json.load(f)

# Load followers
with open("followers_1.json") as f:
    followers_data = json.load(f)

# Extract usernames
following = set([user["title"] for user in following_data["relationships_following"] ])
followers = set([user["string_list_data"][0]["value"] for user in followers_data])

# Find people who don't follow you back
not_following_back = following - followers

print(f"{len(not_following_back)} people don't follow you back:\n")
for user in sorted(not_following_back):
    print(user)

#Find people who follow you but you dont follow
not_followed = followers - following

print(f"{len(not_followed)} people you don't follow but they follow you:\n")
for user in sorted(not_followed):
    print(user)