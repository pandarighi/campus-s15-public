def hitung_kata(s):
    return len(s.split())


def balik_kata(s):
    return " ".join(reversed(s.split()))


def palindrom(s):
    t = "".join(s.split()).lower()
    return t == t[::-1]
