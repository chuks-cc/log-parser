import re

def parse_log(file_path):
    counts = {"INFO": 0, "WARNING": 0, "ERROR": 0}

    with open(file_path, "r") as f:
        for line in f:
            for level in counts.keys():
                if re.search(level, line):
                    counts[level] += 1
    return counts

if __name__ == "__main__":
    log_file = "sample.log"  # replace with your real log file if needed
    results = parse_log(log_file)

    print("Log Summary:")
    for level, count in results.items():
        print(f"{level}: {count}")
