from datetime import date, datetime
import requests


class BirthdayTracker:
    def __init__(self):
        self.base_url = 'https://digidates.de/api/v1'
        self.today = date.today()

    def send_request(self, url, params=None):
        try:
            response = requests.get(url, params=params)
            if response.status_code != 200:
                print(f'Ошибка сервера. Код ответа: {response.status_code}')
                return None
            return response.json()
        except Exception:
            print('Ошибка: не удалось подключиться к серверу или прочитать ответ.')
            return None

    def get_age(self, birth_date_str):
        url = f'{self.base_url}/age/{birth_date_str}'
        return self.send_request(url)

    def get_progress(self, start_str, end_str):
        url = f'{self.base_url}/progress'
        params = {'start': start_str, 'end': end_str}
        return self.send_request(url, params)

    def get_birthday_dates(self, birth_date):
        next_bday = date(self.today.year, birth_date.month, birth_date.day)

        if next_bday < self.today:
            next_bday = date(self.today.year + 1, birth_date.month, birth_date.day)

        prev_bday = date(next_bday.year - 1, birth_date.month, birth_date.day)
        return prev_bday, next_bday

    def start(self):
        print('=== Трекер дня рождения ===')

        while True:
            raw_date = input('Введите дату рождения (ГГГГ-ММ-ДД): ').strip()

            try:
                birth_date = datetime.strptime(raw_date, '%Y-%m-%d').date()
            except ValueError:
                print('Ошибка: неверный формат или несуществующая дата. Попробуйте еще раз.\n')
                continue

            if birth_date > self.today:
                print('Ошибка: дата рождения не может быть в будущем. Попробуйте еще раз.\n')
                continue

            break

        age_data = self.get_age(raw_date)
        if age_data is None:
            return

        prev_bday, next_bday = self.get_birthday_dates(birth_date)
        progress_data = self.get_progress(str(prev_bday), str(next_bday))
        if progress_data is None:
            return

        years = age_data['ageextended']['years']
        months = age_data['ageextended']['months']
        days = age_data['ageextended']['days']

        days_left = (next_bday - self.today).days
        passed_percent = round(progress_data['float'] * 100, 1)
        left_percent = round(100 - passed_percent, 1)

        print('\n--- Результаты ---')
        print(f'Точный возраст: {years} лет, {months} мес., {days} дн.')

        if days_left == 0:
            print('С днем рождения! Ваш новый год начинается сегодня!')
        else:
            print(f'Следующий день рождения: {next_bday} (осталось {days_left} дн.)')
            print(f'Личный год пройден на: {passed_percent}%')
            print(f'До праздника осталось: {left_percent}% года')


tracker = BirthdayTracker()
tracker.start()
