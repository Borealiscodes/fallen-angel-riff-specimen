#!/usr/bin/env python3
"""
Deterministic Symbolic Composition Specimen: 4-Act Theatrical Metal Extension
File: scripts/generate_fallen_angel_riff.py
Scale: D Phrygian Dominant (D, Eb, F#, G, A, Bb, C) | Tempo: 144 BPM
Zero External Dependencies | Zero Copyrighted Audio or Voice Cloning

Lineage:
  - Tier 1 (Artistic Inspiration): Sam Haft, Andrew Underberg, Vivienne Medrano, Jeremy Jordan
  - Tier 2 (Systems Theory): Flyxion (@standardgalactic), Structural Compression (2026)
  - Tier 3 (Software Pipeline): Gabriel Worm (ntworm) & Borealiscodes (Berne Conv. Art. 6bis)
"""

from pathlib import Path
import hashlib
import struct

PPQ = 480          # Ticks per quarter note
TEMPO_BPM = 144    # Driving theatrical rock-metal tempo
MICROSECONDS_PER_BEAT = int(60_000_000 / TEMPO_BPM)


def varlen(value: int) -> bytes:
    """Encode a non-negative integer as a MIDI variable-length quantity."""
    buf = [value & 0x7F]
    value >>= 7
    while value:
        buf.append((value & 0x7F) | 0x80)
        value >>= 7
    return bytes(reversed(buf))


def build_track(events: list[tuple[int, bytes]]) -> bytes:
    """Sort absolute-tick MIDI events and serialize into an MTrk chunk."""
    events.sort(key=lambda e: (e[0], e[1][0] if e[1] else 0))
    raw = bytearray()
    last_tick = 0
    for tick, msg in events:
        delta = max(0, tick - last_tick)
        raw.extend(varlen(delta))
        raw.extend(msg)
        last_tick = tick
    raw.extend(b"\x00\xFF\x2F\x00")  # End of track meta-event
    return b"MTrk" + struct.pack(">I", len(raw)) + bytes(raw)


def add_note(
    events: list[tuple[int, bytes]],
    channel: int,
    start: int,
    dur: int,
    pitch: int,
    vel: int,
) -> None:
    """Schedule deterministic Note On and Note Off events."""
    events.append((start, bytes([0x90 | channel, pitch & 0x7F, vel & 0x7F])))
    events.append((start + dur, bytes([0x80 | channel, pitch & 0x7F, 0])))


def generate_midi_bytes() -> bytes:
    """Generate a byte-identical 32-bar Type 1 Standard MIDI File."""
    # Track 0: Time Signature (4/4) & Tempo (144 BPM)
    meta_events = [
        (0, b"\xFF\x58\x04\x04\x02\x18\x08"),
        (0, b"\xFF\x51\x03" + MICROSECONDS_PER_BEAT.to_bytes(3, "big")),
    ]

    # Track 1 (Ch 0): Overdriven Rhythm Guitar (GM Program 30)
    gtr = [(0, bytes([0xC0, 30]))]
    # Track 2 (Ch 1): Electric Bass Picked (GM Program 34)
    bass = [(0, bytes([0xC1, 34]))]
    # Track 3 (Ch 2): Theatrical String Ensemble / Choir Lead (GM Program 48)
    lead = [(0, bytes([0xC2, 48]))]
    # Track 4 (Ch 9): General MIDI Rock Drum Kit
    drums: list[tuple[int, bytes]] = []

    bar_ticks = PPQ * 4
    eighth = PPQ // 2
    sixteenth = PPQ // 4

    # D Phrygian Dominant Riff Roots: D2, D2, Eb2, F#2, G2, Ab2, A2, D2
    riff_roots = [38, 38, 39, 42, 43, 44, 45, 38]

    for bar in range(32):
        t0 = bar * bar_ticks
        root = riff_roots[bar % len(riff_roots)]
        is_breakdown = 16 <= bar < 24  # Act III: Half-time stomp

        if is_breakdown:
            for beat in (0, 2):
                bt = t0 + beat * PPQ
                add_note(gtr, 0, bt, PPQ * 2 - 20, root, 118)
                add_note(gtr, 0, bt, PPQ * 2 - 20, root + 7, 112)
                add_note(bass, 1, bt, PPQ * 2 - 20, root - 12, 115)
                add_note(lead, 2, bt, PPQ * 2 - 10, root + 24, 98)
            add_note(drums, 9, t0, eighth, 36, 120)           # Kick on beat 1
            add_note(drums, 9, t0 + PPQ * 2, eighth, 38, 122)  # Heavy half-time snare on beat 3
        else:
            # Acts I, II & IV: Syncopated gallop (eighth + two sixteenths)
            for beat in range(4):
                bt = t0 + beat * PPQ
                accent = 116 if beat in (0, 2) else 92
                add_note(gtr, 0, bt, eighth - 10, root, accent)
                add_note(gtr, 0, bt + eighth, sixteenth - 8, root, 84)
                add_note(gtr, 0, bt + eighth + sixteenth, sixteenth - 8, root, 88)
                if beat in (0, 2):
                    add_note(gtr, 0, bt, eighth - 10, root + 7, accent - 6)
                add_note(bass, 1, bt, PPQ - 15, root - 12, 108)

                # Rock drums: Kick on 1 & 3, Snare on 2 & 4, Closed Hi-Hat eighths
                add_note(drums, 9, bt, sixteenth, 42, 85)
                add_note(drums, 9, bt + eighth, sixteenth, 42, 78)
                if beat in (0, 2):
                    add_note(drums, 9, bt, eighth, 36, 118)
                else:
                    add_note(drums, 9, bt, eighth, 38, 120)

            # Acts II & IV: Soaring theatrical string/choir counter-melody
            if bar >= 8:
                lead_pitch = root + 24 + (4 if bar % 4 == 2 else 0)
                add_note(lead, 2, t0, bar_ticks - 30, lead_pitch, 100)

    tracks = [
        build_track(meta_events),
        build_track(gtr),
        build_track(bass),
        build_track(lead),
        build_track(drums),
    ]
    header = b"MThd" + struct.pack(">IHHH", 6, 1, len(tracks), PPQ)
    return header + b"".join(tracks)


def main() -> None:
    out_dir = Path("renders")
    out_dir.mkdir(parents=True, exist_ok=True)
    midi_bytes = generate_midi_bytes()
    out_path = out_dir / "fallen_angel_extended.mid"
    out_path.write_bytes(midi_bytes)
    digest = hashlib.sha256(midi_bytes).hexdigest()
    print(f"Generated {out_path} ({len(midi_bytes)} bytes)")
    print(f"SHA-256: {digest}")


if __name__ == "__main__":
    main()
