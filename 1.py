profit = int(input("Введите выручку: "))
silver = 96
silver_st = 48
gold = silver // 16
silver_profit = silver * silver_st
gold_profit = profit - silver_profit
gold_st = gold_profit // gold
print (gold_st)