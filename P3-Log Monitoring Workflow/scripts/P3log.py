#Import re library
import re
from collections import Counter
# Check for 404 and 500 errors and list IP addresses
status_count = {"404": 0, "500": 0}
ip_addresses = []
# Open the log file for reading and store results in new file
with open("../logs/New_leaf.txt", "r") as logEntry:
    for line in logEntry:
        # Use a regular expression pattern to match status codes
        match = re.search(r'\s(\d{3})\s', line)
        if match:
            status = match.group(1)
            if status in status_count:
                status_count[status] += 1
                # Extract the IP address using a separate pattern
                ip_match = re.search(r'(\d+\.\d+\.\d+\.\d+)', line)
                if ip_match:
                    ip = ip_match.group(1)
                    ip_addresses.append(ip)
#Display the number of 404 errors found and number of 500 errors found in the log file
print("Number of occurrences of '404':", status_count["404"])
print("Number of occurrences of '500':", status_count["500"])
#Creating counter objects and counting occurences of each IP address iterable
ip_counts = Counter(ip_addresses)
sorted_ips = sorted(ip_counts, key=ip_counts.get, reverse=True)
#Sorting the IP addresses from most common to least occurences in log file
print("Sorted IP addresses (most common to least):")
for ip in sorted_ips:
    print(ip, ":", ip_counts[ip])
