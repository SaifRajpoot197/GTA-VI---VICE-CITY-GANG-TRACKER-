import pandas as pd

gang = {
    "Name": ["Jason", "Lucia", "Yasmina", "Tonny", "Brain"],
    "Kills": [27, 25, 3, 6, 10],
    "City": ["Vice City", "Vice City", "Vice City", "Vice City", "Vice City"]
}

for i in range(len(gang["Name"])):
    name = gang["Name"][i]
    kill = gang["Kills"][i]
    if kill >= 20:
        print(name, " - PRO")
    else:
        print(name, " - NOOB")

print("========Add Member========")
def add_member(name, kills, city):
    gang["Name"].append(name)
    gang["Kills"].append(kills)
    gang["City"].append(city)

add_member("Randy", 8, "Vice City")

df = pd.DataFrame(gang)
print(df)

print("========Top Killer========")
print("Top Killer:\n", df.loc[df["Kills"].idxmax()])

print("========Less Kills========")
noob = df[df["Kills"] < 20]
print(noob)

print("========Sorted========")
sort = df.sort_values("Kills",ascending=True)
print(sort)