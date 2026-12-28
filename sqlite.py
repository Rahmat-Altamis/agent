import sqlite3

# 1. Connect to the database (creates the file if it doesn't exist)
conn = sqlite3.connect("messages.db")
cursor = conn.cursor()

# 2. Create a table to store messages
cursor.execute("""
    CREATE TABLE IF NOT EXISTS messages (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        sender TEXT NOT NULL,
        content TEXT NOT NULL,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
""")

# 3. Function to save a message safely
def save_message(sender, content):
    # Use '?' placeholders to prevent SQL injection
    cursor.execute(
        "INSERT INTO messages (sender, content) VALUES (?, ?)",
        (sender, content)
    )
    conn.commit()  # Save the changes to disk

# --- Usage Example ---
save_message("Alice", "Hey, how are you?")
save_message("Bob", "Doing great, thanks!")

# 4. Verify by reading the saved messages back
cursor.execute("SELECT id, sender, content, timestamp FROM messages")
for row in cursor.fetchall():
    print(row)

# 5. Close the connection when your app finishes
conn.close()
