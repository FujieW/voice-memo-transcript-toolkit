# Voice Memo & Subtitle Transcription Handbook

This handbook documents the open audio-inspection utilities, broadcast-safe `.srt` / `.vtt` caption rules, speaker-diarized transcript schemas, and grounded AI meeting-notes prompt specs maintained in the **[Voice Memo Transcript Toolkit](https://github.com/FujieW/voice-memo-transcript-toolkit)** repository.

Every workflow documented here is also available as a ready-to-use web workspace at **[TranscribeVoiceMemo.com](https://transcribevoicememo.com/)**—supporting 12 audio/video formats up to **250 MB or 3 hours** per file with automatic 24-hour raw audio deletion and pay-as-you-go packs (no forced monthly subscription).

## Core Workflows & Online Entry Points

| Workflow | Online Tool | Best Use Case |
| :--- | :--- | :--- |
| **Voice Memo Workspace** | [Transcribe Voice Memo to Text](https://transcribevoicememo.com/) | Upload `.m4a`, `.mp3`, `.wav`, or `.mov` with synced playback, Speaker A/B labels, and AI notes |
| **iPhone `.m4a` Pipeline** | [M4A to Text Converter](https://transcribevoicememo.com/m4a-to-text) | Safari-safe direct uploads for Apple Voice Memos without pre-converting to MP3 |
| **MP3 & Podcast Pipeline** | [MP3 to Text Converter](https://transcribevoicememo.com/mp3-to-text) | Long-form podcasts, Android voice recorders, and Zoom audio exports |
| **Structured AI Notes** | [Voice Memo to Notes AI](https://transcribevoicememo.com/voice-memo-to-notes) | One-click TL;DR summaries, key decisions, action items, follow-up emails, and study notes |
| **Multi-Speaker Interviews** | [Interview Transcription](https://transcribevoicememo.com/interview-transcription) | 1-to-3-hour journalism, UX research, and recruiting interviews with Word `.docx` export |
| **Subtitle Generation** | [Audio to SRT Converter](https://transcribevoicememo.com/audio-to-srt) | Millisecond-accurate `.srt` and `.vtt` captions for Premiere Pro, CapCut, DaVinci Resolve, and YouTube |
| **Free Browser Utilities** | [Free Subtitle & Transcript Tools](https://transcribevoicememo.com/tools) | 5 zero-upload client-side tools for SRT↔TXT, VTT→TXT, SRT→VTT, and timecode shifting |

## Hybrid ASR & Direct-Upload Architecture

1. **Presigned Browser-to-R2 Upload**: Raw files stream directly from iPhone Safari or desktop Chrome to private Cloudflare R2 storage without decoding uncompressed PCM in browser memory or hitting serverless body-size limits.
2. **Diarization-Preserving ASR Routing**: Deepgram Nova-3 handles primary multi-speaker transcription and word-level timestamps, with AssemblyAI configured as a diarization-preserving failover and Groq Whisper powering rapid 90-second anonymous previews across 30+ languages.
3. **Deterministic Formatting & Export**: Transcript utterances convert cleanly into plain text (`.txt`), formatted Microsoft Word (`.docx`), SubRip (`.srt`), and WebVTT (`.vtt`).

Continue to [iPhone .m4a Voice Memos Guide](iphone-m4a-transcription-guide.md) or browse the [SRT & VTT Subtitle Workflows](subtitle-and-caption-workflows.md).
