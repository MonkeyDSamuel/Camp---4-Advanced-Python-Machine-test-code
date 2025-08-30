import random
import time
from collections import deque

class ProviderA:
    def send(self, email_to, body):
        if random.choice([True, False]):
            return True
        raise Exception("Provider A fail")
class ProviderB:
    def send(self, email_to, body):
        if random.choice([True, False]):
            return True
        raise Exception("Provider B fail")

class EmailService:
    def __init__(self):
        self.providers = [ProviderA(), ProviderB()]
        self.sent_emails = set()
        self.rate_limit = deque()
        self.status = {}

    def send_messages(self, message_id, email_to, body):
        # 1. Idempotency
        if message_id in self.sent_emails:
            self.status[message_id] = 'DUPLICATE'
            return 'DUPLICATE'
        
        current_time = time.time()
        # 2. Rate limit (keep only timestamps in the last 60 sec)
        self.rate_limit = deque(ts for ts in self.rate_limit if current_time - ts < 60)
        if len(self.rate_limit) >= 5:
            self.status[message_id] = 'RATE_LIMITED'
            return 'RATE_LIMITED'
        
        self.sent_emails.add(message_id)
        # 3. Send using providers, retry with backoff, then fallback
        for provider in self.providers:
            wait = 1
            while wait <= 8:
                try:
                    provider.send(email_to, body)
                    self.rate_limit.append(current_time)
                    self.status[message_id] = "SENT"
                    return "SENT"
                except Exception:
                    time.sleep(wait)
                    wait *=2
        self.status[message_id] = "FAILED"
        return "FAILED"

    def get_status(self, message_id):
        return self.status.get(message_id, 'MESSAGE_NOT_FOUND')

# Example usage
service = EmailService()
for _ in range(10):
    i = input("Enter message ID: ")
    res = service.send_messages(str(i), "user@test.com", "hi there")
    print(f"Email {i} -> {res}")