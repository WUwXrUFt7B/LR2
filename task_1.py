money_capital = 20000  # Подушка безопасности
salary = 5000          # Ежемесячная зарплата
spend = 6000           # Траты за первый месяц
increase = 0.05        # Ежемесячный рост цен

# Посчитайте количество месяцев, которое можно протянуть без долгов

months = 0                          # счетчик месяцев
capital = money_capital             # текущая подушка
current_spend = spend               # текущие расходы

while capital + salary >= current_spend:
    months += 1                     # прожили ещё один месяц
    capital = capital + salary - current_spend  # обновили подушку
    current_spend *= (1 + increase)            # рост расходов на следующий месяц

print("Количество месяцев, которое можно протянуть без долгов:", months)
