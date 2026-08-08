import re

EMAIL_REGEX = re.compile(
    r'([a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+)'
)

PHONE_REGEX = re.compile(
    r'(\+?\d[\d\s\-\(\)]{8,15}\d)'
)

NAME_PATTERN = [
    [{"POS": "PROPN"}, {"POS": "PROPN"}],
    [{"POS": "PROPN"}, {"POS": "PROPN"}, {"POS": "PROPN"}]
]