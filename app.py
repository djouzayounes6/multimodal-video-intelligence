"""Streamlit interface for searching video scenes by description."""
import streamlit as st

from src.search import VideoSearch

st.title("Multimodal Video Intelligence")
st.caption("Describe a scene, get the matching moments")
engine = VideoSearch()
video = st.text_input("Video path")
if video and st.button("Index video"):
    engine.index_video(video)
    st.success(f"Indexed {len(engine.entries)} scenes")
query = st.text_input("Search scenes", value="a person riding a bicycle")
if query and engine.entries:
    for entry, score in engine.search(query):
        st.write(f"{score:.3f}s score - {entry['video']} @ {entry['timestamp']:.1f}s")
