# Voice Memo Transcript Toolkit (`.m4a` Inspector · SRT/VTT Formatter · AI Notes Prompts)

Zero-dependency Python utilities, broadcast-safe `.srt` / `.vtt` subtitle converters, speaker-diarized transcript schemas, and structured AI meeting-notes prompt templates built for **iPhone `.m4a` Voice Memos**, **MP3 recordings**, and **multi-speaker interviews**.

These reference utilities and formatting rules power the browser-based transcription workbench at **[TranscribeVoiceMemo.com](https://transcribevoicememo.com/)** (no software install, up to 250 MB / 3 hours per file, automatic 24-hour audio deletion):

- **Main Transcriber**: [Transcribe Voice Memo to Text](https://transcribevoicememo.com/) — upload iPhone `.m4a`, `.mp3`, `.wav`, or `.mov` with clickable timestamps and Speaker A / B labels
- **iPhone Workflow**: [M4A to Text Converter](https://transcribevoicememo.com/m4a-to-text) — Safari-safe direct uploads for Apple Voice Memos with zero MP3 pre-conversion
- **MP3 Workflow**: [MP3 to Text Converter](https://transcribevoicememo.com/mp3-to-text) — long-form podcasts, Android voice recorders, and Zoom audio exports
- **AI Notes Workflow**: [Voice Memo to Notes AI](https://transcribevoicememo.com/voice-memo-to-notes) — structured Meeting Notes (TL;DR, Decisions, Action Items), Clean Transcripts, Follow-Up Emails, and Q&A Study Notes
- **Interview Workflow**: [Interview Transcription](https://transcribevoicememo.com/interview-transcription) — 1-to-3-hour multi-speaker interviews with Speaker A / B diarization and `.docx` export
- **Subtitle Workflow**: [Audio to SRT / VTT Converter](https://transcribevoicememo.com/audio-to-srt) — millisecond-accurate captions ready for Premiere Pro, CapCut, DaVinci Resolve, and YouTube

---

## Repository Structure

```text
voice-memo-transcript-toolkit/
├── tools/
│   ├── transcript_to_srt.py              # Zero-dependency JSON -> .srt / .vtt / .md converter
│   └── m4a_inspector.py                  # Pure-Python ISO BMFF (.m4a/.mp4/.mov) duration & codec inspector
├── prompts/
│   └── meeting-notes-prompts.json        # Grounded prompts for Meeting Notes, Clean Transcript, Follow-Up Email & Study Notes
├── examples/
│   └── sample-transcript.json            # Sample 2-speaker diarized transcript JSON
├── docs/
│   └── iphone-m4a-transcription-guide.md # Technical guide to iPhone .m4a codecs, Safari upload limits & SRT rules
└── LICENSE                               # MIT License
```

---

## 1. Convert Speaker-Diarized JSON to `.srt`, `.vtt`, or Markdown

`tools/transcript_to_srt.py` accepts generic `{utterances: [{speaker, start, end, text}]}`, Deepgram `results.utterances`, and Whisper `segments` JSON files, automatically wrapping long sentences into 42-character, 2-line captions with proportional timing:

```bash
# Broadcast-safe SubRip (.srt) subtitles
python3 tools/transcript_to_srt.py examples/sample-transcript.json --format srt

# WebVTT (.vtt) with Speaker A / Speaker B labels
python3 tools/transcript_to_srt.py examples/sample-transcript.json --format vtt --speakers

# Timestamped Markdown transcript
python3 tools/transcript_to_srt.py examples/sample-transcript.json --format md -o transcript.md
```

Sample `.srt` output:

```srt
1
00:00:00,420 --> 00:00:07,909
Thanks everyone for hopping on. Let's
quickly lock in the iPhone Voice Memos

2
00:00:07,909 --> 00:00:11,850
upload workflow before Friday's release.
```

---

## 2. Inspect iPhone `.m4a` Voice Memos Without `ffmpeg`

`tools/m4a_inspector.py` parses `ftyp` and `moov/mvhd` binary atoms directly in Python standard library to read exact duration, rounded billing minutes, bitrate, and whether a memo was recorded in Compressed AAC (~64 kbps) or Lossless ALAC (~500+ kbps):

```bash
python3 tools/m4a_inspector.py path/to/voice-memo.m4a
```

---

## 3. Structured AI Notes Prompt Templates (`prompts/meeting-notes-prompts.json`)

| Prompt Key | Output Format | Grounding Rule |
| :--- | :--- | :--- |
| `meeting_notes` | TL;DR, Key Takeaways (`[MM:SS]`), Decisions Made, Action Items | Strictly facts stated in transcript |
| `clean_transcript` | Filler-free paragraphs with preserved speaker labels & timestamps | No summarizing or inventing details |
| `follow_up_email` | Subject line, recap, and bulleted next steps with owners | Exact dates, numbers, and language match |
| `study_notes` | Structured topic headings, definitions, and 5–8 Q&A flashcards | Strictly derived from spoken lecture |

---

## 4. Free Browser-Side Subtitle & Transcript Utilities (Zero Uploads)

If you need quick subtitle format conversions or transcript cleanup without running Python locally, all five companion utilities run **100% client-side in your browser** (no account, no server upload, works offline) at **[TranscribeVoiceMemo Free Tools](https://transcribevoicememo.com/tools)**:

| Free Browser Tool | Conversion / Operation | Best For | Processing |
| :--- | :--- | :--- | :--- |
| **[Free Subtitle & Transcript Tools Hub](https://transcribevoicememo.com/tools)** | Full suite directory | Quick access to all 5 zero-upload caption & transcript utilities | 100% Client-Side |
| **[SRT to TXT Converter](https://transcribevoicememo.com/tools/srt-to-txt)** | `.srt` → clean `.txt` | Strip SubRip timestamps, merge fragmented lines into paragraphs, group speaker turns, or keep `[MM:SS]` markers | 100% Client-Side |
| **[TXT to SRT Converter](https://transcribevoicememo.com/tools/txt-to-srt)** | Plain text → `.srt` | Turn scripts or plain transcripts into broadcast-safe 42-char `.srt` cues using speaking speed (WPM) or fixed cue duration | 100% Client-Side |
| **[VTT to TXT Converter](https://transcribevoicememo.com/tools/vtt-to-txt)** | `.vtt` → clean `.txt` | Clean Zoom, Microsoft Teams, and YouTube WebVTT transcripts and merge consecutive lines from the same speaker | 100% Client-Side |
| **[SRT to VTT Converter](https://transcribevoicememo.com/tools/srt-to-vtt)** | `.srt` → `.vtt` | Convert SubRip captions to HTML5-ready WebVTT (`WEBVTT` header + dot millisecond format) for web players | 100% Client-Side |
| **[Subtitle Time Shifter](https://transcribevoicememo.com/tools/subtitle-shifter)** | `.srt` / `.vtt` timecode sync | Fix constant audio offset (`+/-` seconds/ms) and frame-rate drift (`23.976` / `24` / `25` / `29.97` FPS) in browser | 100% Client-Side |

---

## Technical Reference

Read [docs/iphone-m4a-transcription-guide.md](docs/iphone-m4a-transcription-guide.md) for iPhone `.m4a` bitrate sizing, why browser-side PCM decoding crashes iOS Safari on multi-hour files, and `.srt` vs `.vtt` specification details.

## License

[MIT](LICENSE)
