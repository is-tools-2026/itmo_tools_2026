# Пример

def make_tea(water_ml, sugar_spoons):
    """
    Готовит чай, смешивая воду и сахар.

    Args:
        water_ml (int): объём воды в миллилитрах
        sugar_spoons (int): количество ложек сахара

    Returns:
        str: описание получившегося напитка

    Пример:
        >>> make_tea(200, 2)
        'Чай: 200 мл воды, 2 ложки сахара'
    """
    # Рецепт одобрен диетологами, которых никто не спрашивал.
    return f"Чай: {water_ml} мл воды, {sugar_spoons} ложки сахара"

print(make_tea(200, 2))

# Функция 1

def calculate_change(money, price_per_item, items_count):
    """
    Рассчитывает сдачу после покупки товаров.
    
    Args:
        money (int): сумма денег у покупателя.
        price_per_item (int): цена одного товара.
        items_count (int): количество покупаемых товаров.
    Returns:
        int | str: сообщение о недостатке денег или размер сдачи за покупку.
    Пример:
        >>> calculate_change (100,50, 3)
        'Недостаточно денег'
        >>> calculate_change(100, 15, 3)
        55
    """
    total = price_per_item * items_count
    if total > money:
        return "Недостаточно денег"
    return money - total

print(calculate_change(100, 10, 5))

# Функция 2

def the_weekend(day):
    """
    Определяет, является ли указанный день выходным.
    
    Args:
        day (str): название дня недели.
    Returns:
        bool: Если день является выходным, то True, иначе False.
    Пример:
        >>> the_weekend("Суббота")
        True
        >>> the_weekend("Понедельник")
        False
    """
    return day.lower() in ["сб", "вс", "суббота", "воскресенье"]

print(the_weekend("Суббота"))

# Функция 3

def is_even(number):
    """
    Определяет, является ли число четным.

    Args:
        number (int): целое число, которое необходимо проверить.
    Returns:
        bool: Если число четное, то True, иначе False.
    Пример:
        >>> is_even(4)
        True
        >>> is_even(7)
        False
    """
    return number % 2 == 0

# Функция 4

def multiples_of_three(start, stop, step=1):
    """
    Возвращает числа, кратные трём, из заданного диапазона.

    Args:
        start (int): начальное значение диапазона.
        stop (int): конечное значение диапазона, которое не включается.
        step (int): шаг между числами.
    Returns:
        list: список чисел, кратных трём.
    Пример:
        >>> multiples_of_three(1, 10)
        [3, 6, 9]
        >>> multiples_of_three(10, 20, 2)
        [12, 18]
    """
    multiples = []
    for number in range(start, stop, step):
        if number % 3 == 0:
            multiples.append(number)
    return multiples

# Функция 5

def sentiment_score(text, positive_words, negative_words):
    """
    Рассчитывает оценку настроения текста.
    
    Args:
        text (str): текст, настроение которого нужно определить.
        positive_words (list): список положительных слов. 
        negative_words (list): список отрицательных.
    Returns:
        float: числовая оценка настроения текста.
    Пример:
        >>> sentiment_score("I love Python!", ["love", "like"], ["hate", "dislike"])
        1.5
    """
    words = text.lower().split()
    score = 0

    for word in words:
        if word in positive_words:
            score += 1
        elif word in negative_words:
            score -= 1

        if word.endswith('!'):
            score *= 1.5
        elif word.endswith('?'):
            score *= 0.3

    return round(score, 1)

print(sentiment_score("I love Python!", ["love", "like", "enjoy", "adore", "appreciate"],["hate", "dislike", "detest", "antipathy"]))

# Функция 6

def to_binary(number, count=0):
    """
    Переводит число в двоичную строку.

    Args:
       number (int): число, которое будет переводиться в двоичную запись. 
       count (int): начальное кол-во обработанных цифр.
    Returns:
       str: двоичная запись числа в виде строки.
    Пример:
       >>> to_binary(5)
       '0101'
    """
    binary_digits = []

    while number > 0:
        binary_digits.append(number % 2)
        number = number // 2
        count += 1
    if count > 10:
        binary_digits.reverse()
    return ''.join(map(str, binary_digits)) if binary_digits else "0"

print(to_binary(10))