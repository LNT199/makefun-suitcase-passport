"""Print a suitcase's message to Maya.
Save the entry to the output file when that directory is writable."""

entry = "Maya, you zipped your passport in me at the airport, then told the airline 'it's gone.' Nine days by your door, and I'm still holding it."
print(entry)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(entry)
except OSError:
    pass
