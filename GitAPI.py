import requests

url = "https://api.github.com/users/Ramya9698"
data = requests.get(url).json()

name = data.get("name", "Name not set")
login = data.get("login", "Login not set")
followers = data.get("followers", 0)
public_repos = data.get("public_repos", 0)
location = data.get("location")

print("Name:", name)
print("Login:", login)
print("Followers:", followers)


if followers > 10:
    print("Popular user!")
else:
    print("Keep growing!")

if public_repos > 5:
    print("Active contributor!")
else:
    print("Just getting started!")

if location is not None:
    print("Location:", location)
else:
    print("Location not set")