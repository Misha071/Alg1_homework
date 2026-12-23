class AccountMerger:
    def __init__(self):
        self._parent: dict[str, str] = {}
        self._size: dict[str, int] = {}
        self._name: dict[str, str] = {}
        self._without_email: list[str] = []

    def _find(self, email: str) -> str:
        # Сжатие пути сокращает последующие поиски представителя.
        while self._parent[email] != email:
            self._parent[email] = self._parent[self._parent[email]]
            email = self._parent[email]
        return email

    def _union(self, first: str, second: str) -> None:
        a, b = self._find(first), self._find(second)
        if a == b:
            return
        if self._size[a] < self._size[b]:
            a, b = b, a
        self._parent[b] = a
        self._size[a] += self._size[b]

    def add(self, account: list[str]) -> None:
        name, *emails = account
        if not emails:
            self._without_email.append(name)
            return
        for email in emails:
            if email not in self._parent:
                self._parent[email] = email
                self._size[email] = 1
                self._name[email] = name
            self._union(emails[0], email)

    def groups(self) -> list[list[str]]:
        by_root: dict[str, list[str]] = {}
        for email in self._parent:
            by_root.setdefault(self._find(email), []).append(email)

        # При расхождении имён берём первое встретившееся имя компоненты.
        result = []
        for emails in by_root.values():
            name = self._name[emails[0]]
            result.append([name, *sorted(emails)])
        result.extend([name] for name in self._without_email)
        return result


class Solution:
    def accountsMerge(self, accounts: list[list[str]]) -> list[list[str]]:
        merger = AccountMerger()
        for account in accounts:
            merger.add(account)
        return merger.groups()
