from provider import line_at, parse_lrc

lines = parse_lrc("[00:01.00] first\n[00:05.50][00:09.00] again")
assert line_at(lines, 0) == ""
assert line_at(lines, 2) == "first"
assert line_at(lines, 9.5) == "again"