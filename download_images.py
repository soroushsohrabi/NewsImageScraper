import requests


links=[]
with open("news_images.txt", "rt") as f:
    for line in f:
        links.append(line.strip())

for i in range(len(links)):
    print(i)
    web = requests.get(links[i])
    with open("images/"+f"{i}.jpg", "wb") as f:
        for link in links:
            f.write(web.content)