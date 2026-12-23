guide_name = "Python Study Guide"
chapter_number = 5
completion_rate = 0.75
is_published = True
review_note = None

print(guide_name, type(guide_name))
print(chapter_number, type(chapter_number))
print(completion_rate, type(completion_rate))
print(is_published, type(is_published))
print(review_note, type(review_note))

print("guide_name is str:", isinstance(guide_name, str))
print("chapter_number is a number:", isinstance(chapter_number, (int, float)))
print("completion_rate is a number:", isinstance(completion_rate, (int, float)))

print("Exact type of is_published:", type(is_published))
print("is_published belongs to int:", isinstance(is_published, int))
