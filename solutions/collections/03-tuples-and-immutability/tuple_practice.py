learning_record = ("collections", "tuples", 60, True)

print("Record:", learning_record)
print("Length:", len(learning_record))
print("First:", learning_record[0])
print("Last:", learning_record[-1])
print("Middle:", learning_record[1:3])
print("Contains tuples:", "tuples" in learning_record)

phase, topic, minutes, completed = learning_record
print("Phase:", phase)
print("Topic:", topic)
print("Minutes:", minutes)
print("Completed:", completed)

next_topic = ("dictionaries",)
print("Next:", next_topic)
print("Next type:", type(next_topic))

extended_record = learning_record + next_topic
print("Extended:", extended_record)
print("Original:", learning_record)
