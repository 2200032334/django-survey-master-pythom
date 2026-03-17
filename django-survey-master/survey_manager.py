class Survey:
    def __init__(self, limit=100):
        self.limit = limit
        self.responses = []

    def record_response(self, response):
        if len(self.responses) < self.limit:
            self.responses.append(response)
            print("Response recorded successfully.")
        else:
            print("Survey reached its limit. Cannot accept more responses.")
