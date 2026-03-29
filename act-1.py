prices=[635,864,247,325,257,745,245]
minprice=prices[0]
maxprofit=0
for i in prices:
    if i<minprice:
        minprice=i
    profit=i-minprice
    if profit>maxprofit:
        maxprofit=profit
print(f"maximum profit is {maxprofit}")