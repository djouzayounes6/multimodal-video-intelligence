"""Tests for frame sampling cadence."""
from src.frames import sample_frames


def test_sample_frames_handles_empty_video(tmp_path):
    assert sample_frames(str(tmp_path / "missing.mp4")) == []
