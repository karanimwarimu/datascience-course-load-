ugly_numbers = [
    " 0712 34 56 78 ",
    "712-345-678",
    "(+254) 700111222",
    "254711223344",
    "0700.22.11.5",
    " 07 12  345 ",
    "+254-733-88-99-00",
    " 733889900 ",
    "07123 45",
    "0712-3",
    "12345",
    "07O0O11222",     # contains letter "O"
    "++254711223344",
    "+2547 11 22 33 44",
    " 2547-12-99 ",
    "07 00 -- 11--22",
    "  254 700 111 222  ",
    "07-12345-6789",
    "07 123  ",
    "+25470011122X",  # trailing character
    "  0700-111 222  ",
    "7001112",        # less than 8 digits
]
phone_number
" 0712 34 56 78 "
"712-345-678"
"(+254) 700111222"
"254711223344"
"0700.22.11.5"
" 07 12  345 "
"+254-733-88-99-00"
" 733889900 "
"07123 45"
"0712-3"
"12345"
"07O0O11222"
"++254711223344"
"+2547 11 22 33 44"
" 2547-12-99 "
"07 00 -- 11--22"
"  254 700 111 222  "
"07-12345-6789"
"07 123  "
"+25470011122X"
"  0700-111 222  "
"7001112"


"""

👉 What You Can Practice With This Dataset

You can now practice tasks such as:

✅ Cleaning

Remove spaces

Remove dashes

Remove parentheses

Remove dots

Remove letters

Remove duplicated "+"

Standardize to +254… format

✅ Filtering

Keep only digit characters

Remove numbers with < 8 digits

Validate format

✅ Feature Engineering

Extract provider (Safaricom/Airtel)

Identify if number has country code

Normalize into E.164 format
"""