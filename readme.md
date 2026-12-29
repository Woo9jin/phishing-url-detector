# PHISHING_URL_DETECTOR

## 1) WHAT IT DOES
The program takes in an url and returns a danger level (low, medium, high) 
and the reasoning of the flagging.
The program never opens the link itself since opening them could get the user hacked, so instead the url goes through 6 checks.

## 2) HOW TO RUN IT
 1. Must have installed Python 3.9 or newer.
 2. On terminal, run the file by typing "python3 url_detector.py"

Example: 

    Enter a URL: https://paypal-login.pages.dev
    Risk level: high
    - Uses a brand name it does not own
    - Is using a free hosted service

Note: evaluate.py counts how many URLs get flagged in two text files, with one URL per line,
the files (phishing_new.txt, safe_new.txt) must be supplied by the user since the URL files are not on Github.

## 3) THE 6 CHECKS
- **Raw IP Address (3 points):** the domain is an ip address (ipv4) like 192.168.1.1 instead of a name.

- **Usage of a Link Shortener (1 point):** the domain is shortened with a known link shortener like 'bit.ly', 'tinyurl.com', etc.

- **Odd Subdomain (2 points):** the URL has a common ending of a domain (net, com, org) before the last two parts.

- **Domain Has a Lookalike (3 points):** any part of the domain has a lookalike of a known brand like paypal, google, amazon, microsoft, apple, etc with letters swapped for numbers like 0 for o, 1 for l, 3 for e, 5 for s.

- **Brand Misusage (3 points):** any part of the domain that has a known brand like paypal, google, amazon, microsoft, apple, etc but is not the owner of the domain.

- **Free Hosted (2 points):** whether the url is on a free website hosting 
service like '.pages.dev', '.vercel.app', '.github.io'

Low Score: 0 ~ 1 |
Medium Score: 2 ~ 3 |
High Score: 4 and above


## 4) TEST RESULTS

| Version | Phishing caught | Safe wrongly flagged |
|---|---|---|
| First version | 2 / 100 | 1 / 100 |
| Final version | 45 / 100 | 1 / 100 |

"Caught" means rated medium or high. The phishing URLs came from the
OpenPhish feed (Dec 28, 2026), and the safe ones are homepages from a
top 500 websites list. None of them were used while building the checks.

Most of the improvement came from the free hosting check: all 45 caught
URLs were on a free host. An earlier set of 100 URLs, which was used to
improve the checks, scored higher (60 / 100).

## 5) THE LIMITS

- Low does not mean safe, it only means none of the checks found much.

- Random names like a URL '990025.icu' gets past because it has no clues: no brand, no free host, no IP address. Nothing for a check to find.

- Brand names in other countries like 'roblox.com.pt' gets past because the code sees the name is 'roblox' and assumes it's the real Roblox. It can't tell who actually registered it.

- Typos like 'paypall.com' gets past because the lookalike check only swaps digits for letters (1 → l). An extra letter isn't a swap, so it never becomes paypal.

- False warnings could be made on honest sites like a student's github.io page because anyone can use free hosts, honest or not, and the check flags all of them. I accepted this since a false warning costs little, but a missed scam costs a lot.

- Short lists, it only knows 10 brands and 7 free hosts. Anything else gets past those checks.

- Brands stuck to other words will not be flagged since the code checks whether the domain name is in BRANDS (set of many brands). For example accountfacebook.com will get past since 'accountfacebook' is not in a set that contains 'facebook', 'accountfacebook' in {'facebook'} is false.

- Fake usernames that comes before @ will be ignored since get_domain only returns the domain and every checker uses it. This can result in a score of 0, low for URLs with fake usernames (example: google.com@bad.net).