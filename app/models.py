# TODO: Implement your data models here
# Consider what data structures you'll need for:
# - Storing URL mappings
# - Tracking click counts
# - Managing URL metadata



import threading

# In-memory "database" to store the URL mappings.
# The structure is:
# {
#   "short_code": {
#     "original_url": "http://...",
#     "clicks": 0,
#     "created_at": "2023-..."
#   }
# }
url_database = {}

# A thread lock is crucial for handling concurrent requests.
# It ensures that operations modifying the shared url_database
# (like creating a new entry or incrementing a click count)
# are atomic, preventing race conditions.
lock = threading.Lock()