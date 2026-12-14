import datetime as dt


class Record:
    def __init__(self, amount, comment, date=''):
        # ИСПРАВИТЬ: проверить тип amount (число, не bool) и допустимость знака по логике задачи
        self.amount = amount
        # ИСПРАВИТЬ: убрать разрыв после not, вынести разбор даты в отдельный метод и обработать неверный формат/тип (ValueError, TypeError)
        self.date = (
            dt.datetime.now().date() if
            not
            date else dt.datetime.strptime(date, '%d.%m.%Y').date())
        self.comment = comment


class Calculator:
    def __init__(self, limit):
        # ИСПРАВИТЬ: проверить тип/значение limit (число, не bool)
        self.limit = limit
        self.records = []

    def add_record(self, record):
        self.records.append(record)

    def get_today_stats(self):
        # ИСПРАВИТЬ: вынести today = dt.datetime.now().date() до цикла и заменить список [...] на генератор в sum(...)
        return sum([rec.amount for rec in self.records if rec.date == dt.datetime.now().date()])

    def get_week_stats(self):
        today = dt.datetime.now().date()
        # ИСПРАВИТЬ: заменить список [...] на генератор в sum(...); условие 0 <= (today - rec.date).days < 7 читается естественнее
        return sum([rec.amount for rec in self.records if 7 > (today - rec.date).days >= 0])


class CaloriesCalculator(Calculator):
    def get_calories_remained(self):  # Получает остаток калорий на сегодня
        # ИСПРАВИТЬ: переименовать x в понятное имя (например, calories_remained)
        x = self.limit - self.get_today_stats()
        if x > 0:
            return f'Сегодня можно съесть что-нибудь' \
                   f' ещё, но с общей калорийностью не более {x} кКал'
        else:
            # ИСПРАВИТЬ: убрать лишние скобки вокруг строки; сверить по ТЗ поведение при x == 0
            return ('Хватит есть!')


class CashCalculator(Calculator):
    # ИСПРАВИТЬ: использовать 60.0 и 70.0 вместо float(...); при необходимости вынести курсы из констант класса
    USD_RATE = float(60)  # Курс доллар США.
    EURO_RATE = float(70)  # Курс Евро.

    def get_today_cash_remained(self, currency,
                                USD_RATE=USD_RATE, EURO_RATE=EURO_RATE):
        cash_remained = self.limit - self.get_today_stats()

        # ИСПРАВИТЬ: не собирать словарь заново при каждом вызове; привести названия валют и регистр currency к единому виду
        d = {'usd': (USD_RATE, 'USD'), 'eur': (EURO_RATE, 'Euro'), 'rub': (1.0, 'руб')}

        rate = d.get(currency)
        if rate is None:
            return f'Неизвестная валюта {currency}'

        # ИСПРАВИТЬ: защититься от деления на ноль при нулевом курсе (ZeroDivisionError)
        cash_remained /= rate[0]
        # ИСПРАВИТЬ: не вызывать d.get(currency) повторно — распаковать уже полученный rate
        currency_type = d.get(currency)[1]

        if cash_remained > 0:
            # ИСПРАВИТЬ: рассмотреть :.2f вместо round(..., 2) для единообразного вывода двух знаков после запятой
            return (
                f'На сегодня осталось {round(cash_remained, 2)} '
                f'{currency_type}'
            )
        elif cash_remained == 0:
            return 'Денег нет, держись'
        # ИСПРАВИТЬ: заменить elif cash_remained < 0: на else: и привести формат строк к единому стилю
        elif cash_remained < 0:
            return 'Денег нет, держись:' \
                   ' твой долг - {0:.2f} {1}'.format(-cash_remained,
                                                     currency_type)

    def get_week_stats(self):
        # ИСПРАВИТЬ: добавить return перед super().get_week_stats() (сейчас возвращается None) или удалить дублирующий метод
        super().get_week_stats()