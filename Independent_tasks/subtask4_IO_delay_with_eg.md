# I/O Delay with Real Examples

I/O (Input/Output) delays occur when a program has to wait for external systems (like networks, files, or databases) to respond. These delays block the program from moving forward unless handled asynchronously.

## 1. API Calls (HTTP Requests)
```
import requests

response = requests.get("https://api.example.com/data")
print(response.json())
```
**What Happens?**

- The program must wait for the server to send data.

- If the network is slow or the server is busy, this can take seconds.

- During this wait, nothing else in the program can run (if not async).

## 2. Reading Large Files from Disk
```
with open("big_data_file.txt", "r") as file:
    data = file.read()
```
**What Happens?**

- If the file is large, reading it from disk takes time.

- Disk read speed is much slower than RAM.

- The program will be blocked until the file is fully read.

## 3. Waiting on Database Queries
```
import sqlite3

conn = sqlite3.connect("data.db")
cursor = conn.cursor()
cursor.execute("SELECT * FROM large_table")
rows = cursor.fetchall()
```
**What Happens?**

- The query may take time to execute, especially on large tables.

- The program waits while the database processes the query.

- If the DB server is remote or under load, delays can be longer.

### Why These Matter in Async Programming

- These tasks block the main thread in normal (sync) code.

- In async code (with await), the program can do other work while waiting.

- This makes apps faster and more responsive (especially in web servers and UI).

