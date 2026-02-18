import re

CORPUS = "emily.txt"

with open(CORPUS, encoding="utf-8") as f:
    lines = [ l.strip() for l in f.readlines() ]

#Question 1
tot_matches = 0
for line in lines:
    list_of_matches = re.findall("storm", line, re.IGNORECASE)
    if len(list_of_matches) > 0:
        #print("\n" + line)
        for match in list_of_matches:
            #print("\tmatch: " + str(match))
            tot_matches += 1 
print(f"\nThere were {tot_matches} matches in the corpus.\n")

#Question 2
tot_matches = 0
for line in lines:
    list_of_matches = re.findall(r"\blive(?:d|s)?\b", line, re.IGNORECASE)
    if len(list_of_matches) > 0:
        #print("\n" + line)
        for match in list_of_matches:
            #print("\tmatch: " + str(match))
            tot_matches += 1 
print(f"\nThere were {tot_matches} matches in the corpus.\n")

#Question 3
tot_matches = 0
for line in lines:
    list_of_matches = re.findall(r"\bdie(?:d|s)?\b", line, re.IGNORECASE)
    if len(list_of_matches) > 0:
        #print("\n" + line)
        for match in list_of_matches:
            #print("\tmatch: " + str(match))
            tot_matches += 1 
print(f"\nThere were {tot_matches} matches in the corpus.\n")

#Question 4
tot_matches = 0
for line in lines:
    list_of_matches = re.findall(r"\bhousewi[fv]es?\b", line, re.IGNORECASE)
    if len(list_of_matches) > 0:
        #print("\n" + line)
        for match in list_of_matches:
            #print("\tmatch: " + str(match))
            tot_matches += 1 
print(f"\nThere were {tot_matches} matches in the corpus.\n")

#Question 5
for line in lines:
    if re.search(r"\boh\b.*\boh\b", line, re.I):
        print("Line with 'oh' twice:", line)

#Question 6
tot_matches = 0
for line in lines:
    list_of_matches = re.findall("\benough\b.*\benough\b", line, re.I)
    if len(list_of_matches) > 0:
        print("\n" + line)
        for match in list_of_matches:
            print("\tmatch: " + str(match))
            tot_matches += 1 
print(f"\nThere were {tot_matches} matches in the corpus.\n")

#QUestion 7
for line in lines:
    Sunday = re.findall("Sunday", line, re.I)
    Monday = re.findall("Monday", line, re.I)
    Tuesday = re.findall("Tuesday", line, re.I)
    Wednesday = re.findall("Wednesday", line, re.I)
    Thursday = re.findall("Thursday", line, re.I)
    Friday = re.findall("Friday", line, re.I)
    Saturday = re.findall("Saturday", line, re.I)

    all_matches = Sunday + Monday + Tuesday + Wednesday + Thursday + Friday + Saturday
    if len(all_matches) > 0:
        print("\n" + line)
        for match in all_matches:
            print("\tmatch: " + str(match))
            tot_matches += 1 
    #print (all_matches)

months = ["January","February","March","April","May","June","July","August","September","October","November","December"]

tot_matches = 0
month_counts = {month: 0 for month in months}  # initialize counts

for line in lines:
    for month in months:
        matches = re.findall(month, line, re.I)
        month_counts[month] += len(matches)
        tot_matches += len(matches)

for month, count in month_counts.items():
    print(f"{month}: {count}")

most_month = max(month_counts, key=month_counts.get)
print(f"\nMonth with the highest count: {most_month} ({month_counts[most_month]} matches)")
print(f"\nTotal matches in corpus: {tot_matches}")


#Question 9
count = 0
for line in lines:
    if re.search(r"\b(sleep|sleeps|asleep)\b$", line, re.I):
        count += 1
        #print(line)
print(f"Number of lines ending with 'sleep' or 'sleeps' or 'asleep': {count}")

for line in lines:
    # Check for "bee" and "be" as whole words, anywhere in the line
    if re.search(r"\bbee\b", line, re.I) and re.search(r"\bbe\b", line, re.I):
        print(line,"\n")

#Question 12
count = 0
for line in lines:
    if re.search(r"\b(lip|lips)\b\s*$", line, re.I):
        count += 1
        #print(line)
print(f"Number of lines ending with 'lip' or 'lips': {count}")

#Question 13
for line in lines:
    if re.search(r"\blove\b.*\blove\b", line, re.I):
        print("Line with 'love' twice:", line, "\n")

#Question 16
count = 0

for line in lines:
    # Match exactly two words: letters, digits, or apostrophes
    if re.fullmatch(r"\b[\w']+\b\s+\b[\w']+\b", line):
        count += 1

print(f"Number of lines with exactly two words: {count}")