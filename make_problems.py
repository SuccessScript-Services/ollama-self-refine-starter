"""Writes problems.json: 10 small Python tasks, each with hidden unit tests."""
import json

P = []


def add(pid, entry, prompt, tests):
    P.append({"id": pid, "entry": entry, "prompt": prompt, "tests": tests})


add("parse_duration", "parse_duration",
    "Write parse_duration(s) that converts strings like '1h30m', '45s', '2h5s' or '1h2m3s' to a number of "
    "seconds. Units are h, m, s, each at most once, in that order. Return -1 for anything invalid, "
    "including an empty string, units out of order, or a repeated unit.",
    ["assert parse_duration('1h30m') == 5400", "assert parse_duration('45s') == 45",
     "assert parse_duration('2h5s') == 7205", "assert parse_duration('1h2m3s') == 3723",
     "assert parse_duration('') == -1", "assert parse_duration('5m1h') == -1",
     "assert parse_duration('1h1h') == -1", "assert parse_duration('10') == -1"])

add("split_camel", "split_camel",
    "Write split_camel(name) that splits a camelCase or PascalCase identifier into words, keeping "
    "acronyms together: 'parseHTTPResponse' -> ['parse', 'HTTP', 'Response'], 'getID' -> ['get', 'ID'], "
    "'XMLParser' -> ['XML', 'Parser']. Digits stay attached to the word before them.",
    ["assert split_camel('parseHTTPResponse') == ['parse', 'HTTP', 'Response']",
     "assert split_camel('getID') == ['get', 'ID']",
     "assert split_camel('XMLParser') == ['XML', 'Parser']",
     "assert split_camel('simple') == ['simple']",
     "assert split_camel('version2Update') == ['version2', 'Update']"])

add("rle", "rle",
    "Write rle(s) that run-length encodes a string, writing the count only when a character repeats: "
    "'aaabcc' -> '3ab2c'. Return '' for ''.",
    ["assert rle('aaabcc') == '3ab2c'", "assert rle('') == ''", "assert rle('abc') == 'abc'",
     "assert rle('zzzzzzzzzzzz') == '12z'"])

add("median", "median",
    "Write median(xs) for a list of numbers. Even-length lists return the mean of the two middle values "
    "as a float. Raise ValueError for an empty list. Do not modify the input list.",
    ["assert median([3, 1, 2]) == 2", "assert median([4, 1, 3, 2]) == 2.5",
     "xs = [3, 1, 2]; median(xs); assert xs == [3, 1, 2]",
     "try:\n    median([])\n    assert False\nexcept ValueError:\n    pass"])

add("money", "money",
    "Write money(x) that formats a number with a thousands separator and exactly 2 decimals. Negative "
    "numbers go in parentheses with no minus sign: 1234.5 -> '1,234.50', -1234.5 -> '(1,234.50)', "
    "0 -> '0.00'.",
    ["assert money(1234.5) == '1,234.50'", "assert money(-1234.5) == '(1,234.50)'",
     "assert money(0) == '0.00'", "assert money(1000000) == '1,000,000.00'",
     "assert money(-0.5) == '(0.50)'"])

add("valid_ipv4", "valid_ipv4",
    "Write valid_ipv4(s) that returns True only for dotted IPv4 addresses with exactly 4 parts, each "
    "0 to 255, digits only, and no leading zeros ('01' is invalid, '0' is valid).",
    ["assert valid_ipv4('192.168.0.1')", "assert valid_ipv4('0.0.0.0')",
     "assert not valid_ipv4('256.1.1.1')", "assert not valid_ipv4('1.1.1')",
     "assert not valid_ipv4('01.1.1.1')", "assert not valid_ipv4('1.1.1.1.1')",
     "assert not valid_ipv4('1.a.1.1')", "assert not valid_ipv4(' 1.1.1.1')"])

add("leftmost", "leftmost",
    "Write leftmost(xs, target) that binary-searches a sorted list and returns the index of the FIRST "
    "occurrence of target, or -1 if it is absent.",
    ["assert leftmost([1, 2, 2, 2, 3], 2) == 1", "assert leftmost([1, 3], 2) == -1",
     "assert leftmost([], 5) == -1", "assert leftmost([5, 5, 5], 5) == 0"])

add("merge_intervals", "merge_intervals",
    "Write merge_intervals(iv) that merges a list of [start, end] intervals and returns them sorted. "
    "Intervals that only touch, like [1, 2] and [2, 3], are merged too. Return lists, not tuples.",
    ["assert merge_intervals([[1, 3], [2, 6], [8, 10]]) == [[1, 6], [8, 10]]",
     "assert merge_intervals([[1, 2], [2, 3]]) == [[1, 3]]",
     "assert merge_intervals([[5, 6], [1, 2]]) == [[1, 2], [5, 6]]",
     "assert merge_intervals([]) == []"])

add("islands", "islands",
    "Write islands(grid) that counts groups of 1s in a 2D list. Cells connect in all 8 directions, "
    "including diagonals.",
    ["assert islands([[1, 0], [0, 1]]) == 1", "assert islands([[1, 0, 1]]) == 2",
     "assert islands([]) == 0", "assert islands([[0, 0], [0, 0]]) == 0",
     "assert islands([[1, 1, 0, 0], [0, 0, 0, 1], [1, 0, 0, 1]]) == 3"])

add("caesar", "caesar",
    "Write caesar(text, shift) that shifts letters by shift places, wrapping around, keeping case, and "
    "leaving other characters unchanged. shift can be negative or larger than 26.",
    ["assert caesar('Hello, World!', 3) == 'Khoor, Zruog!'", "assert caesar('abc', -1) == 'zab'",
     "assert caesar('xyz', 29) == 'abc'", "assert caesar('', 5) == ''"])

add("title_case", "title_case",
    "Write title_case(s) that capitalizes every word except the small words a, an, the, and, of, in, on, "
    "which stay lowercase unless they are the first or last word. Words are separated by single spaces.",
    ["assert title_case('the lord of the rings') == 'The Lord of the Rings'",
     "assert title_case('a tale of two cities') == 'A Tale of Two Cities'",
     "assert title_case('what it stands on') == 'What It Stands On'",
     "assert title_case('') == ''"])

add("chunk", "chunk",
    "Write chunk(xs, n) that splits a list into lists of length n. Pad the last one with None so every "
    "chunk has length n. Raise ValueError if n < 1.",
    ["assert chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5, None]]",
     "assert chunk([], 3) == []", "assert chunk([1, 2], 2) == [[1, 2]]",
     "try:\n    chunk([1], 0)\n    assert False\nexcept ValueError:\n    pass"])

add("flatten", "flatten",
    "Write flatten(xs, depth) that flattens nested lists by at most depth levels. depth=1 removes one "
    "level of nesting. depth=0 returns a copy of the list unchanged.",
    ["assert flatten([1, [2, [3, [4]]]], 1) == [1, 2, [3, [4]]]",
     "assert flatten([1, [2, [3, [4]]]], 2) == [1, 2, 3, [4]]",
     "assert flatten([1, [2]], 0) == [1, [2]]", "assert flatten([], 5) == []"])

add("spiral", "spiral",
    "Write spiral(m) that returns the elements of a 2D list in clockwise spiral order, starting at the "
    "top-left. Rows can have any equal length, including non-square matrices.",
    ["assert spiral([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [1, 2, 3, 6, 9, 8, 7, 4, 5]",
     "assert spiral([[1, 2, 3, 4], [5, 6, 7, 8]]) == [1, 2, 3, 4, 8, 7, 6, 5]",
     "assert spiral([[1], [2], [3]]) == [1, 2, 3]", "assert spiral([]) == []"])

add("wrap", "wrap",
    "Write wrap(text, width) that word-wraps text into a list of lines no longer than width. Never split "
    "a word; a word longer than width goes on its own line. No leading or trailing spaces on any line.",
    ["assert wrap('the quick brown fox', 10) == ['the quick', 'brown fox']",
     "assert wrap('a verylongword b', 5) == ['a', 'verylongword', 'b']",
     "assert wrap('', 5) == []", "assert wrap('one', 3) == ['one']"])

add("roman", "roman_to_int",
    "Write roman_to_int(s) that converts a Roman numeral (upper or lower case) to an integer. Return -1 "
    "for invalid input such as 'IIII', 'IC' or an empty string.",
    ["assert roman_to_int('MCMXCIV') == 1994", "assert roman_to_int('xiv') == 14",
     "assert roman_to_int('IIII') == -1", "assert roman_to_int('IC') == -1",
     "assert roman_to_int('') == -1"])

add("sort_words", "sort_words",
    "Write sort_words(words) that sorts words by length, shortest first, and words of equal length in "
    "REVERSE alphabetical order.",
    ["assert sort_words(['bb', 'a', 'ccc', 'aa']) == ['a', 'bb', 'aa', 'ccc']",
     "assert sort_words([]) == []", "assert sort_words(['b', 'c', 'a']) == ['c', 'b', 'a']"])

add("business_days", "business_days",
    "Write business_days(start, end) that takes two ISO date strings 'YYYY-MM-DD' and returns the number "
    "of weekdays (Mon-Fri) strictly BETWEEN them, excluding both endpoints. Return 0 if end <= start.",
    ["assert business_days('2026-12-07', '2026-12-11') == 3",
     "assert business_days('2026-12-11', '2026-12-14') == 0",
     "assert business_days('2026-12-10', '2026-12-10') == 0",
     "assert business_days('2026-12-01', '2026-12-31') == 21"])

add("dedupe", "dedupe",
    "Write dedupe(xs) that removes duplicates case-insensitively from a list of strings, keeping the "
    "LAST occurrence of each and preserving the order of the kept items.",
    ["assert dedupe(['a', 'B', 'A', 'b', 'c']) == ['A', 'b', 'c']",
     "assert dedupe([]) == []", "assert dedupe(['x', 'y']) == ['x', 'y']"])

add("next_perm", "next_perm",
    "Write next_perm(xs) that returns a NEW list with the next lexicographic permutation of xs. If xs is "
    "the last permutation, return the first (sorted ascending). Do not modify xs.",
    ["assert next_perm([1, 2, 3]) == [1, 3, 2]", "assert next_perm([3, 2, 1]) == [1, 2, 3]",
     "assert next_perm([1, 1, 5]) == [1, 5, 1]",
     "xs = [1, 2, 3]; next_perm(xs); assert xs == [1, 2, 3]"])

KEEP = ["rle", "median", "money", "valid_ipv4", "merge_intervals", "caesar", "chunk",
        "roman", "business_days", "next_perm"]
P = [p for p in P if p["id"] in KEEP]
assert len(P) == 10
json.dump(P, open("problems.json", "w"), indent=1)
print(len(P), "problems written")
