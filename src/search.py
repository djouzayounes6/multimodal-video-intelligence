"""Natural-language scene retrieval over an indexed video library."""
from .embed import FrameEmbedder
from .frames import sample_frames


class VideoSearch:
    def __init__(self):
        self.embedder = FrameEmbedder()
        self.entries = []

    def index_video(self, path, interval_seconds=1.0):
        frames = sample_frames(path, interval_seconds)
        vectors = self.embedder.embed_frames(frames)
        for (timestamp, frame), vector in zip(frames, vectors):
            self.entries.append({"video": path, "timestamp": timestamp, "vector": vector})

    def search(self, query, top_k=8):
        import numpy as np
        query_vector = self.embedder.embed_text(query).flatten()
        scores = [(entry, float(np.dot(entry["vector"].flatten(), query_vector)))
                  for entry in self.entries]
        return sorted(scores, key=lambda item: -item[1])[:top_k]
