import re

CORPUS = "emily.txt"

with open(CORPUS, encoding="utf-8") as f:
    lines = [ l.strip() for l in f.readlines() ]

regex = input ("Enter a regex (or 'done'): ")
while regex != "done":
    tot_matches = 0
    for line in lines:
        list_of_matches = re.findall(regex, line, re.IGNORECASE)
        if len(list_of_matches) > 0:
            print("\n" + line)
            for match in list_of_matches:
                print("\tmatch: " + str(match))
                tot_matches += 1
    print(f"\nThere were {tot_matches} matches in the corpus.\n")
    regex = input("Enter a regex (or 'done'): ")
