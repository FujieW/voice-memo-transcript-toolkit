# SRT & VTT Subtitle Workflows & Free Browser Tools

SubRip (`.srt`) and WebVTT (`.vtt`) are the two dominant text-based caption formats across video editors (Premiere Pro, CapCut, DaVinci Resolve), meeting platforms (Zoom, Microsoft Teams), and HTML5 web players.

## 1. Key Format Differences (`.srt` vs. `.vtt`)

| Specification | SubRip (`.srt`) | WebVTT (`.vtt`) |
| :--- | :--- | :--- |
| **Header** | None (starts directly with cue `1`) | Required `WEBVTT` first line |
| **Millisecond Separator** | Comma (`00:01:12,450`) | Period (`00:01:12.450`) |
| **Cue Numbers** | Mandatory sequential integers (`1, 2, 3...`) | Optional cue identifiers |
| **Broadcast Line Wrap** | Max **42 characters/line**, max **2 lines/cue** | Max **42 characters/line**, supports `<v Speaker>` tags |
| **Typical Sources** | NLE exports, YouTube, [Audio to SRT Converter](https://transcribevoicememo.com/audio-to-srt) | Zoom cloud recordings, Microsoft Teams, HTML5 `<track>` |

## 2. Fixing Timecode Offset & Frame-Rate Drift

Caption desynchronization usually comes from two distinct causes:

- **Constant Offset**: An intro bumper or trimmed silence shifts every caption by a fixed `+2.5s` or `-0.8s`. Apply a uniform delta `t' = max(0, t + offset_ms)`.
- **Frame-Rate (FPS) Drift**: Subtitles authored against `23.976 fps` playback gradually drift out of sync on a `25 fps` or `29.97 fps` timeline (~3.6 seconds per hour). Fix by scaling timestamps linearly: `t' = t * (source_fps / target_fps)`.

## 3. Five Free Client-Side Subtitle & Transcript Utilities

When you do not want to run local Python scripts, all five utilities below execute **100% inside your browser** using pure JavaScript (zero uploads, no sign-up, works offline) inside the **[Free Subtitle & Transcript Tools Hub](https://transcribevoicememo.com/tools)**:

| Free Tool | Operation | When to Use It |
| :--- | :--- | :--- |
| **[SRT to TXT Converter](https://transcribevoicememo.com/tools/srt-to-txt)** | `.srt` → `.txt` | Strip sequence numbers and timecodes, merge fragmented lines into readable paragraphs, or keep compact `[MM:SS]` markers |
| **[TXT to SRT Converter](https://transcribevoicememo.com/tools/txt-to-srt)** | `.txt` → `.srt` | Generate valid 42-char `.srt` subtitle files from a script using speaking speed (WPM) or fixed cue duration |
| **[VTT to TXT Converter](https://transcribevoicememo.com/tools/vtt-to-txt)** | `.vtt` → `.txt` | Clean Zoom, Microsoft Teams, and YouTube `.vtt` transcripts and merge consecutive utterances by the same speaker |
| **[SRT to VTT Converter](https://transcribevoicememo.com/tools/srt-to-vtt)** | `.srt` → `.vtt` | Convert `.srt` files into spec-compliant HTML5 `WEBVTT` tracks with dot millisecond separators |
| **[Subtitle Time Shifter](https://transcribevoicememo.com/tools/subtitle-shifter)** | `.srt` / `.vtt` resync | Apply constant `+/-` time shifts and `23.976 / 24 / 25 / 29.97` FPS drift correction instantaneously |

## 4. Generating Captions Directly From Audio

If you are starting from raw audio or video rather than an existing script, **[Audio to SRT Converter](https://transcribevoicememo.com/audio-to-srt)** transcribes `.m4a`, `.mp3`, `.wav`, `.mp4`, and `.mov` files up to 250 MB / 3 hours directly into millisecond-accurate `.srt` and `.vtt` captions.
