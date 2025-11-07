class RagEngine:
    def __init__(self):
        self.docs = []

    def upsert(self, doc_id, text):
        self.docs.append({'id': doc_id, 'text': text})

    def query(self, query_text, k=3):
        hits = [d for d in self.docs if query_text.lower() in d['text'].lower()]
        return hits[:k]


rag = RagEngine()

