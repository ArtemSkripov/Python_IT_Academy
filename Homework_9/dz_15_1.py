from abc import ABC, abstractmethod


class NotificationError(Exception):
    pass


class InvalidRecipientError(NotificationError):
    pass


class NotificationSendError(NotificationError):
    pass


class Notification(ABC):
    def __init__(self, recipient):
        if not self.validate_recipient(recipient):
            raise InvalidRecipientError('Некорректный получатель')
        self.recipient = recipient

    @abstractmethod
    def send(self, text):
        pass

    @staticmethod
    @abstractmethod
    def validate_recipient(recipient):
        pass

    @classmethod
    def from_config(cls, config):
        return cls(config['recipient'])

    def __str__(self):
        return f'{self.__class__.__name__}: {self.recipient}'


class EmailNotification(Notification):
    @staticmethod
    def validate_recipient(recipient):
        return '@' in recipient

    def send(self, text):
        if not text:
            raise NotificationSendError('Ошибка отправки Email')
        print(f'Email на {self.recipient}: {text}')


class SMSNotification(Notification):
    @staticmethod
    def validate_recipient(recipient):
        return recipient.startswith('+')

    def send(self, text):
        if not text:
            raise NotificationSendError('Ошибка отправки SMS')
        print(f'SMS на {self.recipient}: {text}')


class PushNotification(Notification):
    @staticmethod
    def validate_recipient(recipient):
        return len(recipient) > 5

    def send(self, text):
        if not text:
            raise NotificationSendError('Ошибка отправки Push')
        print(f'Push на {self.recipient}: {text}')


def send_all(items, text):
    for item in items:
        item.send(text)


n1 = EmailNotification('user@mail.ru')
n2 = SMSNotification('+375291234567')
n3 = PushNotification.from_config({'recipient': 'device_12345'})

items = [n1, n2, n3]
for item in items:
    print(item)

send_all(items, 'Привет!')

try:
    bad = EmailNotification('user_mail.ru')
except InvalidRecipientError as e:
    print(e)

try:
    n1.send('')
except NotificationSendError as e:
    print(e)
