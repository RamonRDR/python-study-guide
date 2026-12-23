def remaining_pages(total_pages, pages_read):
    return total_pages - pages_read


print(remaining_pages(20, 7))
print(remaining_pages(0, 0))
print(remaining_pages(20, 0))
print(remaining_pages(20, 20))
