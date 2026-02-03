s       = "s##u##r##y##a"
# letters = ""
# hashes  = ""

# for char in s:
#     if char == "#":
#         hashes = hashes + char
#     else:
#         letters = letters + char

# print(letters)
# print(letters+hashes)
# print(hashes+letters)

name = s.replace('#', '')
hash_count = s.count('#')
hashes = '#' * hash_count
print(name)
print(name,hashes)
print(hashes,name)

