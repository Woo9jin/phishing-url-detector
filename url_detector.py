"""Rate how risky a URL looks, using only its text. Never opens the link."""


def get_domain(url: str) -> str:
    """Return the domain of url in lowercase.

    Preconditions:
        - url starts with 'http://' or 'https://'

    >>> get_domain('https://bit.ly/verify-acct')
    'bit.ly'
    >>> get_domain('https://BIT.LY?x=1')
    'bit.ly'
    >>> get_domain('http://203.0.113.5#top')
    '203.0.113.5'
    >>> get_domain('https://example.com/a?next=/b')
    'example.com'
    >>> get_domain('https://paypal.com@evil.com/login')
    'evil.com'
    >>> get_domain('https://bit.ly:443/abc')
    'bit.ly'
    >>> get_domain('https://example.com/@user')
    'example.com'
    >>> get_domain('https://paypal.com:pw@evil.com')
    'evil.com'
    """

    parts = url.split('/')
    parts2 = parts[2].split('#')[0]
    parts3 = parts2.split('?')[0]
    parts4 = parts3.split('@')[-1]
    parts5 = parts4.split(':')[0]
    return parts5.lower()


def has_ip_address(url: str) -> bool:
    """Return whether the domain of url is a raw IPv4 address.

    Preconditions:
    - url.startswith('http://') or url.startswith('https://')

    >>> has_ip_address('http://203.0.113.5/login')
    True
    >>> has_ip_address('https://www.google.com/search')
    False
    >>> has_ip_address('http://203.0.113.5:8080/login')
    True
    >>> has_ip_address('https://example.com/203.0.113.5')
    False
    >>> has_ip_address('http://999.1.1.1/login')
    False
    >>> has_ip_address('https://www.mail.google.com/inbox')
    False
    >>> has_ip_address('http://203.0.113.5?id=1')
    True
    """

    ipv4 = get_domain(url)

    nums = ipv4.split('.')

    if len(nums) != 4:
        return False

    for n in nums:
        if not n.isdigit() or not(0 <= int(n) <= 255):
            return False
    return True


def is_shortened(url: str) -> bool:
    """Return whether the domain of url is a known link shortener.

    Known shorteners: bit.ly, tinyurl.com, t.co, is.gd, ow.ly

    Preconditions:
        - url starts with 'http://' or 'https://'

    >>> is_shortened('https://bit.ly/verify-acct')
    True
    >>> is_shortened('http://tinyurl.com/abc123')
    True
    >>> is_shortened('https://t.co')
    True
    >>> is_shortened('https://www.microsoft.com/login')
    False
    >>> is_shortened('https://example.com/bit.ly')
    False
    >>> is_shortened('https://BIT.LY/abc')
    True
    >>> is_shortened('https://bit.ly?x=1')
    True
    """

    known = {'bit.ly', 'tinyurl.com', 't.co', 'is.gd', 'ow.ly'}

    return get_domain(url) in known


def has_odd_subdomains(url: str) -> bool:
    """Return whether a common ending appears in the domain of url
    before its last two parts.

    The parts of a domain are the pieces between the dots.
    Common endings: com, net, org

    Preconditions:
        - url starts with 'http://' or 'https://'

    >>> has_odd_subdomains('https://paypal.com.login.evil.com')
    True
    >>> has_odd_subdomains('https://paypal.com.evil.com/login')
    True
    >>> has_odd_subdomains('https://www.mail.google.com')
    False
    >>> has_odd_subdomains('https://www.amazon.com.au')
    False
    >>> has_odd_subdomains('https://example.com/paypal.com.evil.com')
    False
    """

    common_endings = {'com', 'net', 'org'}
    parts = get_domain(url).split('.')
    new_p = parts[0:-2]

    for val in new_p:
        if val in common_endings:
            return True
    return False


def is_lookalike(url: str) -> bool:
    """Return whether any part of the domain of url is a known brand
    with letters swapped for digits.

    Brands: paypal, google, amazon, microsoft, apple
    Swaps: 0 for o, 1 for l, 3 for e, 5 for s

    Preconditions:
        - url starts with 'http://' or 'https://'

    >>> is_lookalike('https://paypa1.com')
    True
    >>> is_lookalike('https://www.g00gle.com/login')
    True
    >>> is_lookalike('https://amaz0n.login.evil.com')
    True
    >>> is_lookalike('https://www.paypal.com')
    False
    >>> is_lookalike('https://example1.com')
    False
    >>> is_lookalike('https://example.com/paypa1')
    False
    >>> is_lookalike('https://paypa1-login.com')
    True
    >>> is_lookalike('https://my-shop.com')
    False
    """

    brands = {'paypal', 'google', 'amazon', 'microsoft', 'apple'}
    looks = {'0':'o', '1':'l', '3':'e', '5':'s'}
    parts = get_domain(url).replace('-', '.').split('.')
    

    for part in parts:
        new = ''
        for ch in part:
            if ch in looks:
                new += looks[ch]
            else:
                new += ch
        if part != new and new in brands:
            return True
    return False


def misuses_brand(url: str) -> bool:
    """Return whether a known brand is in the domain of url
    but is not the owner of that domain.

    The owner is the part just before the ending.
    Brands: paypal, google, amazon, microsoft, apple

    Preconditions:
        - url starts with 'http://' or 'https://'

    >>> misuses_brand('https://paypal.evil.com')
    True
    >>> misuses_brand('https://secure-paypal-login.com')
    True
    >>> misuses_brand('https://www.paypal.com/signin')
    False
    >>> misuses_brand('https://example.com')
    False
    >>> misuses_brand('https://www.amazon.com.au')
    False
    >>> misuses_brand('https://www.amazon.co.uk')
    False
    >>> misuses_brand('https://login-paypal.com')
    True
    >>> misuses_brand('https://login-amazon.co.uk')
    True
    >>> misuses_brand('https://localhost')
    False
    >>> misuses_brand('https://co.uk')
    False
    >>> misuses_brand('https://com.au')
    False
    """
    
    brands = {'paypal', 'google', 'amazon', 'microsoft', 'apple'}
    parts = get_domain(url).replace('-', '.').split('.')
    hyphen_parts = get_domain(url).split('.')

    if len(hyphen_parts) < 2:
        return False

    owner = hyphen_parts[-2]

    if (hyphen_parts[-2] == 'com' or hyphen_parts[-2] == 'co') and len(hyphen_parts) > 2:
        owner = hyphen_parts[-3]

    return owner not in brands and any([x in brands for x in parts])


def is_free_hosted(url: str) -> bool:
    """Return whether url is on a free website hosting service.

    Preconditions:
        - url starts with 'http://' or 'https://'

    >>> is_free_hosted('https://roblox-login-page.pages.dev/charts')
    True
    >>> is_free_hosted('http://www.instagram-seven-xi.vercel.app/')
    True
    >>> is_free_hosted('https://www.google.com')
    False
    >>> is_free_hosted('https://pages.dev.evil.com')
    False
    """

    free_hosts = {'.pages.dev', '.vercel.app', '.github.io', '.gitbook.io',
                  '.blogspot.com', '.netlify.app', '.workers.dev'}

    domain = get_domain(url)
    return any([domain.endswith(x) for x in free_hosts])

def score_url(url: str) -> tuple[int, list[str]]:
    """Return the total risk points of url and the reasons for them.

    Reasons are in this order:
    IP address, shortener, odd subdomains, lookalike, misused brand.

    Preconditions:
        - url starts with 'http://' or 'https://'

    >>> score_url('https://www.google.com')
    (0, [])
    >>> score_url('https://bit.ly/verify-acct')
    (1, ['Uses a link shortener'])
    >>> score_url('http://203.0.113.5/login')
    (3, ['Domain is a raw IP address'])
    >>> score_url('https://paypa1.com.login.evil.com')
    (5, ['Has odd subdomains', 'Looks like a known brand'])
    >>> score_url('https://paypal.evil.com')
    (3, ['Uses a brand name it does not own'])
    >>> score_url('https://paypal.com.login.evil.com')
    (5, ['Has odd subdomains', 'Uses a brand name it does not own'])
    >>> score_url('https://my-page.pages.dev')
    (2, ['Is using a free hosted service'])
    """
    score = 0
    comments = []

    if has_ip_address(url):
        score += 3
        comments.append('Domain is a raw IP address')

    if is_shortened(url):
        score += 1
        comments.append('Uses a link shortener')

    if has_odd_subdomains(url):
        score += 2
        comments.append('Has odd subdomains')

    if is_lookalike(url):
        score += 3
        comments.append('Looks like a known brand')

    if misuses_brand(url):
        score += 3
        comments.append('Uses a brand name it does not own')

    if is_free_hosted(url):
        score += 2
        comments.append('Is using a free hosted service')

    return score, comments


def main() -> None:
    """Ask the user for a URL and print its risk level and reasons.

    If the URL does not start with 'http://' or 'https://',
    add 'https://' to the front before scoring it.

    Risk levels: 0-1 is low, 2-3 is medium, 4 or more is high.
    """
    url = input('Enter a URL: ')
    url = url.lower().strip()
    if not url.startswith('https://') and not url.startswith('http://'):
        url = 'https://' + url

    score, comments = score_url(url)

    if 0 <= score <= 1:
        level = 'low'
    elif 2 <= score <= 3:
        level = 'medium'
    else:
        level = 'high'

    print(f'Risk level: {level}')

    for comment in comments:
        print(f'- {comment}')


if __name__ == '__main__':
    import doctest
    doctest.testmod()
    main()
    
    