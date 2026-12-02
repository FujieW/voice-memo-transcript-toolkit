#!/usr/bin/env python3
"""
Convert speaker-diarized JSON transcripts into broadcast-safe .srt, .vtt,
or timestamped Markdown (.md) with zero third-party dependencies.

Supports:
  - Generic schema: {"utterances": [{"speaker", "start", "end", "text"}]}
  - Deepgram JSON:  {"results": {"utterances": [...]}}
  - Whisper JSON:   {"segments": [{"start", "end", "text", "speaker"?}]}

Usage:
  python3 tools/transcript_to_srt.py examples/sample-transcript.json --format srt
  python3 tools/transcript_to_srt.py examples/sample-transcript.json --format vtt --speakers
  python3 tools/transcript_to_srt.py examples/sample-transcript.json --format md
"""

from __future__ import annotations

import argparse
import json
import sys
import textwrap
from pathlib import Path
from typing import Any


def format_timestamp(seconds: float, separator: str = ",") -> str:
    total_ms = max(0, int(round(seconds * 1000)))
    hours, rem = divmod(total_ms, 3_600_000)
    minutes, rem = divmod(rem, 60_000)
    secs, ms = divmod(rem, 1_000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d}{separator}{ms:03d}"


def format_mmss(seconds: float) -> str:
    total = max(0, int(seconds))
    mins, secs = divmod(total, 60)
    return f"{mins:02d}:{secs:02d}"


def extract_utterances(data: dict[str, Any]) -> list[dict[str, Any]]:
    raw = (
        data.get("utterances")
        or data.get("results", {}).get("utterances")
        or data.get("segments")
        or []
    )
    items: list[dict[str, Any]] = []
    for seg in raw:
        text = str(seg.get("text") or seg.get("transcript") or "").strip()
        if not text:
            continue
        start = float(seg.get("start", 0.0))
        end = float(seg.get("end", start + 1.0))
        if end <= start:
            end = start + 0.5
        speaker = seg.get("speaker")
        if isinstance(speaker, int):
            speaker_label = f"Speaker {chr(65 + (speaker % 26))}"
        elif speaker:
            speaker_label = str(speaker).strip()
        else:
            speaker_label = ""
        items.append(
            {
                "speaker": speaker_label,
                "start": start,
                "end": end,
                "text": text,
            }
        )
    return items


def split_caption_cues(
    utterances: list[dict[str, Any]],
    max_chars: int = 42,
    max_lines: int = 2,
    include_speakers: bool = False,
) -> list[tuple[float, float, str]]:
    """Split long utterances proportionally into readable 1-2 line caption cues."""
    cues: list[tuple[float, float, str]] = []
    max_block_chars = max_chars * max_lines

    for u in utterances:
        prefix = f"{u['speaker']}: " if include_speakers and u["speaker"] else ""
        full_text = f"{prefix}{u['text']}".strip()
        wrapped_lines = textwrap.wrap(
            full_text, width=max_chars, break_long_words=False, break_on_hyphens=False
        )
        if not wrapped_lines:
            continue

        blocks = [
            "\n".join(wrapped_lines[i : i + max_lines])
            for i in range(0, len(wrapped_lines), max_lines)
        ]
        if len(blocks) == 1 or len(full_text) <= max_block_chars:
            cues.append((u["start"], u["end"], "\n".join(wrapped_lines[:max_lines])))
            continue

        total_chars = sum(len(b) for b in blocks) or 1
        duration = max(0.5, u["end"] - u["start"])
        cursor = u["start"]
        for idx, block in enumerate(blocks):
            share = duration * (len(block) / total_chars)
            next_cursor = u["end"] if idx == len(blocks) - 1 else cursor + share
            cues.append((cursor, next_cursor, block))
            cursor = next_cursor

    return cues


def render_srt(cues: list[tuple[float, float, str]]) -> str:
    blocks = []
    for idx, (start, end, text) in enumerate(cues, start=1):
        blocks.append(
            f"{idx}\n{format_timestamp(start, ',')} --> {format_timestamp(end, ',')}\n{text}"
        )
    return "\n\n".join(blocks) + "\n"


def render_vtt(cues: list[tuple[float, float, str]]) -> str:
    blocks = ["WEBVTT"]
    for start, end, text in cues:
        blocks.append(
            f"{format_timestamp(start, '.')} --> {format_timestamp(end, '.')}\n{text}"
        )
    return "\n\n".join(blocks) + "\n"


def render_markdown(utterances: list[dict[str, Any]]) -> str:
    lines = ["# Transcript", ""]
    for u in utterances:
        stamp = f"[{format_mmss(u['start'])}]"
        speaker = f" **{u['speaker']}:**" if u["speaker"] else ""
        lines.append(f"- `{stamp}`{speaker} {u['text']}")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Convert JSON speech-to-text transcripts to SRT, VTT, or Markdown."
    )
    parser.add_argument("input", type=Path, help="Path to transcript JSON file")
    parser.add_argument(
        "--format",
        choices=("srt", "vtt", "md"),
        default="srt",
        help="Output format (default: srt)",
    )
    parser.add_argument(
        "--max-chars",
        type=int,
        default=42,
        help="Maximum characters per subtitle line (default: 42)",
    )
    parser.add_argument(
        "--speakers",
        action="store_true",
        help="Prefix SRT/VTT cues with Speaker A / Speaker B labels",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        help="Optional output file path (prints to stdout if omitted)",
    )
    args = parser.parse_args()

    data = json.loads(args.input.read_text(encoding="utf-8"))
    utterances = extract_utterances(data)
    if not utterances:
        print("Error: no utterances or segments found in input JSON.", file=sys.stderr)
        return 1

    if args.format == "md":
        rendered = render_markdown(utterances)
    else:
        cues = split_caption_cues(
            utterances,
            max_chars=args.max_chars,
            include_speakers=args.speakers,
        )
        rendered = render_srt(cues) if args.format == "srt" else render_vtt(cues)

    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
    else:
        sys.stdout.write(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
