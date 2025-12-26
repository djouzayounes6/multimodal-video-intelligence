"""Embed sampled frames with a CLIP vision tower."""
import torch
import clip


class FrameEmbedder:
    def __init__(self, model_name="ViT-B/32"):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.model, self.preprocess = clip.load(model_name, device=self.device)

    def embed_frames(self, frames):
        from PIL import Image
        tensors = []
        for _, frame in frames:
            image = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)) if hasattr(cv2, "cvtColor") else Image.fromarray(frame)
            tensors.append(self.preprocess(image))
        batch = torch.stack(tensors).to(self.device)
        with torch.no_grad():
            features = self.model.encode_image(batch)
        return (features / features.norm(dim=-1, keepdim=True)).cpu().numpy()

    def embed_text(self, query):
        tokens = clip.tokenize([query]).to(self.device)
        with torch.no_grad():
            features = self.model.encode_text(tokens)
        return (features / features.norm(dim=-1, keepdim=True)).cpu().numpy()


import cv2  # noqa: E402
