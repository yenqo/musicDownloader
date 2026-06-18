with open("log.txt", 'r', encoding='utf-8') as f:
    lines = f.readlines()
    for line in lines:
        if "fail" in line.lower():
            with open('failed_links.txt', 'a', encoding='utf-8') as fail_file:
                fail_file.write(line)