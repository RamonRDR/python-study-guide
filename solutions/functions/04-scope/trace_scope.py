language = "Python"


def describe_topic(topic):
    label = f"{language}: {topic}"
    return label


result = describe_topic("scope")
print(result)
