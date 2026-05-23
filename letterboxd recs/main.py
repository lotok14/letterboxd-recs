import csv

def imdbId(mId):
    with open('links.csv', mode='r', newline='', encoding='utf-8') as file:
        lines = file.readlines()
        diff = len(lines)//2
        x = diff
        while(True):
            line = lines[x].split(",")
            if(line[0] == mId):
                return line[1]
            diff = diff//2
            if(diff == 0):
                diff = 1
            multi = 1 if int(line[0]) < int(mId) else -1
            x += multi * diff

def name(mId):
    mId = str(mId)
    with open('movies.csv', mode='r', newline='', encoding='utf-8') as file:
        lines = file.readlines()
        diff = len(lines)//2
        x = diff
        while(True):
            line = lines[x].split(",")
            if(line[0] == mId):
                if(line[1][0] == "\""):
                    line[1] = line[1].replace("\"", "") + line.pop(2)[-8:-1]
                return line[1]
            diff = diff//2
            if(diff == 0):
                diff = 1
            multi = 1 if int(line[0]) < int(mId) else -1
            x += multi * diff

for e in [(318, 102929), (356, 100296), (296, 98409), (2571, 93808), (593, 90330)]:
    print(name(e[0]))
popularity = {}
with open('ratings.csv', mode ='r', newline='', encoding='utf-8')as file:
    csvFile = csv.reader(file)
    for i, line in enumerate(csvFile):
        if(i==0):
            continue
        mid = int(line[1])
        if(mid not in popularity):
            popularity[mid] = 0
        popularity[mid] += 1
popularityList = sorted(popularity.items(), key = lambda x: x[1], reverse = True)
res = popularityList[:5]
print(res)


    
