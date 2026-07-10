from pydub import AudioSegment
import os


def get_audio_duration(audio_path):
    """
    Returns the audio duration in MM min SS sec format.
    """

    if not os.path.exists(audio_path):
        return "Unknown"

    try:
        audio = AudioSegment.from_file(audio_path)

        duration_seconds = len(audio) / 1000

        minutes = int(duration_seconds // 60)
        seconds = int(duration_seconds % 60)

        return f"{minutes} min {seconds} sec"

    except Exception:
        return "Unknown"


def get_audio_size(audio_path):
    """
    Returns the audio file size in MB.
    """

    if not os.path.exists(audio_path):
        return "0 MB"

    size = os.path.getsize(audio_path)

    size_mb = size / (1024 * 1024)

    return f"{size_mb:.2f} MB"


def get_audio_extension(audio_path):
    """
    Returns the file extension.
    """

    return os.path.splitext(audio_path)[1].replace(".", "").upper()


def audio_information(audio_path):
    """
    Returns all audio information as a dictionary.
    """

    return {
        "duration": get_audio_duration(audio_path),
        "size": get_audio_size(audio_path),
        "format": get_audio_extension(audio_path)
    }