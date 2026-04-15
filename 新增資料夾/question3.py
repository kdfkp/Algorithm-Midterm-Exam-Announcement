# filepath: /c:/Users/user/Desktop/新增資料夾/3/question3.py
def min_coins(amount):
    coins = [25, 10, 5, 1]
    used = []
    for coin in coins:
        while amount >= coin:
            amount -= coin
            used.append(coin)
    return used

used = min_coins(63)
print("Number of coins:", len(used))
print("Coins used:", used)