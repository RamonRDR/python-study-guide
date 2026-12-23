request = {
    "action": "download",
    "file": "guide.pdf",
    "size_mb": 8,
}

match request:
    case {"action": "download", "size_mb": size_mb} if size_mb <= 10:
        print("Small download")
    case {"action": "download"}:
        print("Large download")
    case _:
        print("Other action")
