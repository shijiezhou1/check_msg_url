import re

URL_RE = re.compile(
    r"""
    \b
    (?:https?://)?                          # optional http/https
    (?:www\.)?                              # optional www

    (?:                                     # host:
        localhost                           #   localhost
        |
        (?:\d{1,3}\.){3}\d{1,3}             #   IPv4
        |
        (?:[a-z0-9-]+\.)+[a-z]{2,}          #   domain
    )

    (?:\:\d{2,5})?                          # optional port
    (?:/[^\s]*)?                            # optional path/query/fragment
    \b
    """,
    re.IGNORECASE | re.VERBOSE,
)


def contains_url(text: str) -> bool:
    return URL_RE.search(text) is not None


if __name__ == "__main__":
    tests = [
        # http/https + domain
        "visit http://example.com",
        "visit https://example.com",
        "visit https://sub.example.com",
        "visit https://sub.sub2.example.co.uk",
        "go to https://example.com/path",
        "go to https://example.com/path/to/page",
        "go to https://example.com/path?query=1",
        "go to https://example.com/path?query=1&x=2",
        "go to https://example.com/path#anchor",
        "go to https://example.com/path?query=1#anchor",
        "trailing punctuation https://example.com.",
        "wrapped (https://example.com)",

        # with www
        "visit www.example.com",
        "visit www.example.co.uk",
        "www.example.com/path",
        "www.example.com/path?query=1#anchor",

        # bare domains (no scheme, no www)
        "example.com",
        "sub.example.com",
        "example.co.uk/path",
        "example.io?query=1",
        "example.dev#hash",
        "text before example.com text after",

        # localhost
        "http://localhost",
        "http://localhost:3000",
        "localhost:8000",
        "localhost/path",
        "http://localhost/path?x=1#y",

        # IPv4
        "http://127.0.0.1",
        "http://127.0.0.1:8080",
        "127.0.0.1",
        "192.168.0.1/api",
        "10.0.0.1:5000/path?x=1#y",

        # ports with domains
        "https://example.com:443",
        "example.com:8080",
        "www.example.com:8443/path",

        # uppercase / mixed case
        "HTTPS://EXAMPLE.COM",
        "WwW.ExAmPlE.CoM/Path",

        # edge-ish user inputs
        "newline\nexample.com\nend",
        "tabs\twww.example.com\tend",
        "brackets[example.com]end",
        "quotes 'example.com' end",
        "multiple urls: example.com and https://example.org/test",

        # non-URLs (should be False)
        "example",
        "example.",
        "just text",
        "not a url: http//example.com",
        "not a url: http:/example.com",
        "not a url: www",
        "not a url: com",
        "not a url: 999.999.999.999",
        "not a url: http://999.999.999.999",
        "email test: user@example.com",
        "file path: C:\\Users\\name\\file.txt",
    ]

    for t in tests:
        print(f"{t!r} -> {contains_url(t)}")


    
