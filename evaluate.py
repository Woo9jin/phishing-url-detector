"""Measure how well the URL detector does on lists of real URLs."""
from url_detector import score_url


def count_flagged(urls: list[str]) -> int:
    """Return how many of urls are rated medium or high risk.

    Preconditions:
        - every url starts with 'http://' or 'https://'

    >>> count_flagged(['https://paypa1.com', 'https://www.google.com'])
    1
    >>> count_flagged(['https://bit.ly/abc'])
    0
    >>> count_flagged([])
    0
    """

    counter = 0
    for url in urls:
        score, _ = score_url(url)
        if score >= 2:
            counter += 1
    return counter


def read_urls(filename: str) -> list[str]:
    """Return the URLs in the file called filename, one per line.

    >>> urls = read_urls('safe.txt')
    >>> len(urls)
    100
    >>> urls[0].startswith('https://')
    True
    >>> urls[0].endswith('\\n')
    False
    """
    data = []
    with open(filename) as file:
        for line in file:
            line = line.strip()
            data.append(line)
    return data


if __name__ == '__main__':
    import doctest
    doctest.testmod()

    data_phish = read_urls('phishing_new.txt')
    amount_phish = count_flagged(data_phish)

    data_safe = read_urls('safe_new.txt')
    amount_safe = count_flagged(data_safe)

    print(f'Phishing caught: {amount_phish} out of {len(data_phish)}')
    print(f'Safe wrongly flagged: {amount_safe} out of {len(data_safe)}')
