str=input("enter one sentence")
slpited_str=str.split()
print(slpited_str)   
longest = slpited_str[0]
for i in slpited_str:
    if len(i) > len(longest):
        longest = i

print(longest)