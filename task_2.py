salary = 5000  # Ежемесячная зарплата
spend = 6000  # Траты за первый месяц
months = 10  # Количество месяцев, которое планируется протянуть без долгов
increase = 0.03  # Ежемесячный рост цен

# Рассчитайте подушку безопасности, чтобы протянуть 10 месяцев без долгов

capital_needed = 0          # сколько всего нужно из подушки
current_spend = spend       # траты в текущем месяце

for _ in range(months):
    deficit = current_spend - salary      # сколько не хватает зарплаты
    if deficit > 0:
        capital_needed += deficit         # добавляем к общей подушке
    current_spend *= (1 + increase)       # увеличиваем траты на следующий месяц

money_capital = round(capital_needed)     # округляем до целого

print(f"Подушка безопасности, чтобы протянуть {months} месяцев без долгов:", money_capital)
