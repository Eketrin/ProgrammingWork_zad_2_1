
def calc(sentence):

    numbers = {
        'ноль': 0, 'один': 1, 'два': 2, 'три': 3, 'четыре': 4, 'пять': 5,
        'шесть': 6, 'семь': 7, 'восемь': 8, 'девять': 9, 'десять': 10,
        'одиннадцать': 11, 'двенадцать': 12, 'тринадцать': 13, 'четырнадцать': 14,
        'пятнадцать': 15, 'шестнадцать': 16, 'семнадцать': 17, 'восемнадцать': 18,
        'девятнадцать': 19, 'двадцать': 20, 'тридцать': 30, 'сорок': 40,
        'пятьдесят': 50, 'шестьдесят': 60, 'семьдесят': 70, 'восемьдесят': 80,
        'девяносто': 90, 'сто': 100, 'двести': 200, 'триста': 300, 'четыреста': 400,
        'пятьсот': 500, 'шестьсот': 600, 'семьсот': 700, 'восемьсот': 800,
        'девятьсот': 900
    }

    # Обратный словарь
    num_to_word = {v: k for k, v in numbers.items()}
    # преобразует слова в число
    def words_to_number(words):
        if not words:
            return 0

        # обрадотка дробных чисел
        if 'и' in words:
            idx = words.index('и')
            whole_part = words[:idx]
            fractional_part = words[idx + 1:]

            whole = sum(numbers.get(w, 0) for w in whole_part)

            # работа с дробной частью
            fractional = 0
            i = 0
            while i < len(fractional_part):
                if fractional_part[i] in numbers:
                    num_val = numbers[fractional_part[i]]
                    if i + 1 < len(fractional_part) and fractional_part[i + 1] in ['сотых', 'тысячных']:
                        if fractional_part[i + 1] == 'сотых':
                            fractional += num_val / 100
                        else:
                            fractional += num_val / 1000
                        i += 1  # пропускаем знаменатель
                    else:
                        fractional += num_val / 100  # по умолчанию сотые
                i += 1

            return whole + fractional

        return sum(numbers.get(w, 0) for w in words)
    # преобразует число в слова
    def number_to_words(num):
        if num == 0:
            return "ноль"

        # обработка дробных чисел
        if isinstance(num, float) and num != int(num):
            whole = int(num)
            fractional = round(num - whole, 3)  # округление до тысячных

            whole_text = number_to_words(whole)

            # Преобразуем дробную часть в текст
            fractional_int = int(round(fractional * 1000))

            # Упрощаем если возможно
            if fractional_int % 10 == 0:
                fractional_int //= 10
                denominator = "сотых"
            else:
                denominator = "тысячных"

            # Преобразуем числитель в слова
            if fractional_int in num_to_word:
                frac_text = num_to_word[fractional_int]
            else:
                # Для составных дробных чисел
                if fractional_int < 100:
                    # Двузначные числа
                    tens = (fractional_int // 10) * 10
                    units = fractional_int % 10
                    if tens in num_to_word and units in num_to_word:
                        frac_text = f"{num_to_word[tens]} {num_to_word[units]}"
                    else:
                        frac_text = str(fractional_int)
                else:
                    # Трехзначные числа
                    hundreds = (fractional_int // 100) * 100
                    remainder = fractional_int % 100
                    if hundreds in num_to_word:
                        if remainder == 0:
                            frac_text = num_to_word[hundreds]
                        elif remainder in num_to_word:
                            frac_text = f"{num_to_word[hundreds]} {num_to_word[remainder]}"
                        else:
                            tens_rem = (remainder // 10) * 10
                            units_rem = remainder % 10
                            if tens_rem in num_to_word and units_rem in num_to_word:
                                frac_text = f"{num_to_word[hundreds]} {num_to_word[tens_rem]} {num_to_word[units_rem]}"
                            else:
                                frac_text = str(fractional_int)
                    else:
                        frac_text = str(fractional_int)

            return f"{whole_text} и {frac_text} {denominator}"

        # Целые числа
        if num in num_to_word:
            return num_to_word[num]

        # Составные числа (21-99)
        if num < 100:
            tens = (num // 10) * 10
            units = num % 10
            if units == 0:
                return num_to_word[tens]
            else:
                return f"{num_to_word[tens]} {num_to_word[units]}"

        # Для чисел >= 900 возвращаем числом
        return str(num)
    # для преобразования в обратную польскую запись
    def to_polish(elements):
        output = []
        stack = []
        precedence = {'плюс': 1, 'минус': 1, 'умножить': 2, 'разделить': 2}

        for elem in elements:
            if isinstance(elem, (int, float)):
                output.append(elem)
            elif elem in precedence:
                while (stack and stack[-1] != '(' and
                       precedence.get(stack[-1], 0) >= precedence[elem]):
                    output.append(stack.pop())
                stack.append(elem)
            elif elem == '(':
                stack.append(elem)
            elif elem == ')':
                while stack and stack[-1] != '(':
                    output.append(stack.pop())
                if stack and stack[-1] == '(':
                    stack.pop()

        while stack:
            output.append(stack.pop())

        return output
    # Вычисляет выражение в обратной польской записи
    def execute_polish(opz):
        stack = []

        for elem in opz:
            if isinstance(elem, (int, float)):
                stack.append(elem)
            else:
                if len(stack) < 2:
                    return "Ошибка: недостаточно операндов"
                b = stack.pop()
                a = stack.pop()

                if elem == 'плюс':
                    stack.append(a + b)
                elif elem == 'минус':
                    stack.append(a - b)
                elif elem == 'умножить':
                    stack.append(a * b)
                elif elem == 'разделить':
                    if b == 0:
                        return "Ошибка: деление на ноль"
                    stack.append(a / b)

        return stack[0] if stack else 0

    # основная логика
    try:
        # предобработка выражения
        sentence = (sentence.replace('скобка открывается', '( ')
                      .replace('скобка закрывается', ') ')
                      .replace(' на ', ' '))

        words = sentence.split()

        # парсим
        elements = []
        i = 0
        while i < len(words):
            if words[i] in ['(', ')', 'плюс', 'минус', 'умножить', 'разделить']:
                elements.append(words[i])
                i += 1
            else:
                # Собираем число из нескольких слов
                number_words = []
                while (i < len(words) and
                       words[i] not in ['(', ')', 'плюс', 'минус', 'умножить', 'разделить']):
                    number_words.append(words[i])
                    i += 1

                if number_words:
                    num_val = words_to_number(number_words)
                    elements.append(num_val)

        # проверяем скобки
        stack = []
        for elem in elements:
            if elem == '(':
                stack.append(elem)
            elif elem == ')':
                if not stack:
                    return "Ошибка: неправильное количество скобок"
                stack.pop()
        if stack:
            return "Ошибка: неправильное количество скобок"

        # преобразуем в обратную польскую запись и вычисляем
        opz = to_polish(elements)
        result = execute_polish(opz)

        if isinstance(result, str):
            return result

        # Округляем дробные числа до тысячных
        if isinstance(result, float):
            result = round(result, 3)

        return number_to_words(result)
    except Exception as e:
        return f"Ошибка: {str(e)}"


# тест
print(calc("пять плюс два"))
print(calc("двадцать два минус восемь"))

print(calc("шесть плюс два умножить на четыре"))  # 14
print(calc("три умножить на два плюс три"))  # 9

print(calc("скобка открывается шесть плюс два скобка закрывается умножить на четыре"))  # 32

# ноль и девятьсот пятьдесят два тысячных
print(calc("двадцать разделить на двадцать один"))
# два и восемьсот сорок один тысячных
print(calc("сорок восемь и тридцать одна сотая разделить на семнадцать"))
print(calc("десять разделить на три"))  # три и триста тридцать три тысячных
