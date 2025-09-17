class SearchResult:
    def __init__(self, term, first_result, url, timestamp, status, execution_time):
        self.term = term
        self.first_result = first_result
        self.url = url
        self.timestamp = timestamp
        self.status = status
        self.execution_time = execution_time