from collections import Counter

class Author:
    def __init__(self, name):
        self._name = name if isinstance(name, str) and len(name) > 0 else None
        self._articles = []

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        # name is IMMUTABLE → ignore all assignments
        pass

    def articles(self):
        return self._articles if self._articles else None

    def magazines(self):
        mags = list({article.magazine for article in self._articles})
        return mags if mags else None

    def add_article(self, magazine, title):
        if isinstance(magazine, Magazine) and isinstance(title, str):
            return Article(self, magazine, title)

    def topic_areas(self):
        if not self._articles:
            return None
        categories = list({article.magazine.category for article in self._articles})
        return categories if categories else None


class Magazine:
    all = []

    def __init__(self, name, category):
        self._name = name if isinstance(name, str) and 2 <= len(name) <= 16 else None
        self._category = category if isinstance(category, str) and len(category) > 0 else None
        self._articles = []
        Magazine.all.append(self)

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        # Must be mutable, BUT invalid values must be ignored
        if isinstance(value, str) and 2 <= len(value) <= 16:
            self._name = value
        # else: ignore assignment

    @property
    def category(self):
        return self._category

    @category.setter
    def category(self, value):
        if isinstance(value, str) and len(value) > 0:
            self._category = value
        # else: ignore assignment

    def articles(self):
        return self._articles if self._articles else None

    def contributors(self):
        authors = list({article.author for article in self._articles})
        return authors if authors else None

    def article_titles(self):
        titles = [article.title for article in self._articles]
        return titles if titles else None

    def contributing_authors(self):
        counter = Counter(article.author for article in self._articles)
        authors = [author for author, count in counter.items() if count > 2]
        return authors if authors else None


class Article:
    all = []

    def __init__(self, author, magazine, title):
        self._author = author if isinstance(author, Author) else None
        self._magazine = magazine if isinstance(magazine, Magazine) else None
        self._title = title if isinstance(title, str) and len(title) >= 5 else None

        Article.all.append(self)

        if self._author:
            self._author._articles.append(self)

        if self._magazine:
            self._magazine._articles.append(self)

    @property
    def author(self):
        return self._author

    @author.setter
    def author(self, value):
        if isinstance(value, Author):
            self._author = value
            value._articles.append(self)

    @property
    def magazine(self):
        return self._magazine

    @magazine.setter
    def magazine(self, value):
        if isinstance(value, Magazine):
            self._magazine = value
            value._articles.append(self)

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        # title is IMMUTABLE → ignore all assignments
        pass

