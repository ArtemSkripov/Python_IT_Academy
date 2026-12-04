class HistoryIterator:
    def __init__(self, items):
        self.items = items
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.items):
            raise StopIteration
        item = self.items[self.index]
        self.index += 1
        return item


class History:
    def __init__(self, actions):
        self.actions = actions

    def __iter__(self):
        return HistoryIterator(self.actions)


history = History(['login', 'open_profile', 'edit_profile', 'logout'])

for action in history:
    print(action)

for action in history:
    print(action)
