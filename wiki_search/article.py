class Article:
    """Модель статьи из результатов поиска Википедии."""

    def __init__(self, page_id: int, title: str, snippet: str):
        self.page_id = page_id
        self.title = title
        self.snippet = snippet

    def get_url(self) -> str:
        """Формирует прямую ссылку на статью по её pageid."""
        return f"https://wikipedia.org{self.page_id}"
