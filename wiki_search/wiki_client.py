import urllib.error
import urllib.parse
import urllib.request


class WikiApiClient:
    """Клиент для выполнения поисковых запросов к API Википедии."""

    BASE_URL = "https://wikipedia.org" + "/w/api.php"

    def search(self, query: str) -> str:
        """Отправляет поисковый запрос и возвращает JSON-строку."""
        params = {
            "action": "query",
            "list": "search",
            "utf8": "",
            "format": "json",
            "srsearch": query,
        }
        encoded_params = urllib.parse.urlencode(params)
        url = f"{self.BASE_URL}?{encoded_params}"

        request = urllib.request.Request(
            url,
            headers={
                "User-Agent": "UniversityOOPTask/1.0 (https://github.com; student@example.com) Python-urllib"
            },
        )

        try:
            with urllib.request.urlopen(request, timeout=10) as response:
                body = response.read().decode("utf-8")
                if not body.strip():
                    raise ConnectionError("Сервер вернул пустой ответ.")
                return body
        except urllib.error.HTTPError as e:
            raise ConnectionError(f"Ошибка HTTP {e.code}: {e.reason}")
        except urllib.error.URLError as e:
            raise ConnectionError(f"Ошибка сети при обращении к Википедии: {e.reason}")
        except TimeoutError:
            raise ConnectionError("Превышено время ожидания ответа от сервера.")

