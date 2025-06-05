N,M = map(int,input().split(" "))

favorites = []
favorites.append([])
for i in range(N):
    favorites.append(list(map(int,input().split(" "))))


donuts = [0 for _ in range(M+1)]

answers = []

for i in range(N,0,-1):

    if donuts[favorites[i][0]] == 0:
        donuts[favorites[i][0]] = i

    if donuts[favorites[i][0]] > i:
        cow = favorites[i] 
        cur = cow[0]
        num = i

        while donuts[cur] != 0:
            imposter = donuts[cur]
            if imposter < num:
                break
            if favorites[imposter][0] == cur:
                
                temp = cur
                cur = favorites[imposter][1]
                donuts[temp] = num
                num = imposter


            else:
                donuts[cur] = num
                break
    

        donuts[cur] = num

    elif donuts[favorites[i][1]] > i:
        cow = favorites[i] 
        cur = cow[1]
        num = i

        while donuts[cur] != 0:
            imposter = donuts[cur]
            if imposter < num:
                break
            if favorites[imposter][0] == cur:
                
                temp = cur
                cur = favorites[imposter][1]
                donuts[temp] = num
                num = imposter


            else:
                donuts[cur] = num
                break
    

        donuts[cur] = num


    count = 0
    for i in range(len(donuts)):
        if donuts[i] != 0:
            count += 1
    answers.append(count)

 

for i in range(len(answers)-1,-1,-1):
    print(answers[i])





