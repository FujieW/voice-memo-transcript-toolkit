# iPhone Voice Memos (`.m4a`) Technical Guide for Transcription Pipelines

iPhone Voice Memos save recordings in the `.m4a` (MPEG-4 Audio / ISO BMFF) container format. While standard across Apple devices, `.m4a` files frequently trigger subtle bugs in web uploaders and speech-to-text pipelines.

## 1. Codec & File Size Reference

iOS Settings → **Voice Memos → Audio Quality** offers two modes:

| iOS Setting | Codec inside `.m4a` | Typical Bitrate | 60-Min File Size | 3-Hour File Size |
| :--- | :--- | :---: | :---: | :---: |
| **Compressed** (default) | AAC-LC (mono, 48 kHz) | ~64 kbps | ~29 MB | ~86 MB |
| **Lossless** | Apple Lossless (ALAC) | ~500–800 kbps | ~225–360 MB | ~675 MB+ |

Use `python3 tools/m4a_inspector.py recording.m4a` to check duration, `ftyp` brand (`M4A `), and whether a file was recorded in Compressed AAC or Lossless ALAC before uploading.

## 2. Why Browser Uploaders Fail on Long iPhone `.m4a` Files

1. **Client-side WebAssembly / `AudioContext.decodeAudioData` OOM on iOS Safari**: Decoding a 2-hour `.m4a` into uncompressed 32-bit float PCM inside mobile Safari requires ~1.4 GB of RAM and crashes the browser tab.
2. **Serverless request body caps (4.5 MB – 10 MB)**: Proxying audio through standard serverless API routes rejects recordings longer than ~10 minutes.
3. **Solution**: Stream the raw `.m4a` directly from the browser to private object storage (e.g., Cloudflare R2 or S3) via a presigned `PUT` URL, then pass a short-lived signed read URL to an asynchronous ASR engine that natively decodes `.m4a` (AAC/ALAC) without client-side MP3 conversion.

## 3. Broadcast-Safe SRT & VTT Subtitle Rules

When converting transcripts for Premiere Pro, CapCut, DaVinci Resolve, or YouTube:

- Keep each line under **42 characters** and each cue to **1–2 lines**.
- Use comma millisecond separators (`00:01:12,450`) for **`.srt`** and dot separators (`00:01:12.450`) with a leading `WEBVTT` header for **`.vtt`**.
- Never let `end <= start`; enforce a minimum 500 ms display floor on short interjections.

## 4. Zero-Install Web Alternative

If you prefer not to run local scripts, **[TranscribeVoiceMemo.com](https://transcribevoicememo.com/m4a-to-text)** implements this direct-upload pipeline in the browser (up to 250 MB / 3 hours per `.m4a` or `.mp3` file, automatic Speaker A/B diarization, AI meeting notes, `.docx`/`.srt`/`.vtt` export, and automatic 24-hour file deletion).
