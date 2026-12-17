#!/usr/bin/env python3
"""
Deterministic Symbolic Composition Specimen: 96-Bar Bullet-Hell Boss-Battle Extension
File: scripts/generate_fallen_angel_riff.py
Scale: D Phrygian Dominant (D, Eb, F#, G, A, Bb, C) | Tempo: 144 BPM | Duration: ~160s
Zero External Dependencies | Zero Copyrighted Audio or Voice Cloning

Lineage:
  - Tier 1 (Artistic Inspiration): Sam Haft, Andrew Underberg, Vivienne Medrano, Toby Fox (Undertale aesthetic)
  - Tier 2 (Systems Theory): Flyxion (@standardgalactic), Structural Compression (2026)
  - Tier 3 (Software Pipeline): Gabriel Worm (ntworm) & Borealiscodes (Berne Conv. Art. 6bis)
"""

from pathlib import Path
import hashlib
import struct

PPQ = 480          # Ticks per quarter note
TEMPO_BPM = 144    # 96 bars @ 144 BPM = exactly 160.0 seconds (2m 40s)
MICROSECONDS_PER_BEAT = int(60_000_000 / TEMPO_BPM)

# D Phrygian Dominant intervals above root (semitones): 1, b2, 3, 4, 5, b6, b7
PHRYGIAN_DOM = [0, 1, 4, 5, 7, 8, 10, 12]


def varlen(value: int) -> bytes:
    buf = [value & 0x7F]
    value >>= 7
    while value:
        buf.append((value & 0x7F) | 0x80)
        value >>= 7
    return bytes(reversed(buf))


def build_track(events: list[tuple[int, bytes]]) -> bytes:
    events.sort(key=lambda e: (e[0], e[1][0] if e[1] else 0))
    raw = bytearray()
    last_tick = 0
    for tick, msg in events:
        delta = max(0, tick - last_tick)
        raw.extend(varlen(delta))
        raw.extend(msg)
        last_tick = tick
    raw.extend(b"\x00\xFF\x2F\x00")
    return b"MTrk" + struct.pack(">I", len(raw)) + bytes(raw)


def add_note(
    events: list[tuple[int, bytes]],
    channel: int,
    start: int,
    dur: int,
    pitch: int,
    vel: int,
) -> None:
    events.append((start, bytes([0x90 | channel, pitch & 0x7F, vel & 0x7F])))
    events.append((start + dur, bytes([0x80 | channel, pitch & 0x7F, 0])))


def generate_midi_bytes() -> bytes:
    """Generate a byte-identical 96-bar (~2m 40s) Type 1 Standard MIDI File."""
    meta_events = [
        (0, b"\xFF\x58\x04\x04\x02\x18\x08"),
        (0, b"\xFF\x51\x03" + MICROSECONDS_PER_BEAT.to_bytes(3, "big")),
    ]

    gtr = [(0, bytes([0xC0, 30]))]      # Ch 0: Overdriven Guitar
    bass = [(0, bytes([0xC1, 34]))]     # Ch 1: Electric Bass (Picked)
    organ = [(0, bytes([0xC2, 19]))]    # Ch 2: Church/Gothic Organ
    arp = [(0, bytes([0xC3, 80]))]      # Ch 3: Square Lead (Retro Bullet-Hell Arps)
    drums: list[tuple[int, bytes]] = [] # Ch 9: Rock Drum Kit

    bar_ticks = PPQ * 4
    eighth = PPQ // 2
    sixteenth = PPQ // 4

    # 8-bar harmonic progression in D Phrygian Dominant: D2, D2, Eb2, F#2, G2, Ab2, A2, Bb2->A2
    riff_roots = [38, 38, 39, 42, 43, 44, 45, 46]

    for bar in range(96):
        t0 = bar * bar_ticks
        root = riff_roots[bar % len(riff_roots)]

        # 6-Act Boss-Battle Structure (16 bars per act):
        # Act 1 (0..15):  The Bluff / Intro Gallop
        # Act 2 (16..31): Main Confrontation Riff + Square Melody
        # Act 3 (32..47): Bullet-Hell 16th-Note Cascade + Driving Bass
        # Act 4 (48..63): Half-Time Gothic Organ Breakdown
        # Act 5 (64..79): Escalated Register Boss Theme (Octave Lift)
        # Act 6 (80..95): Final Double-Time Climax & Unresolved Trill Cadence
        act = (bar // 16) + 1
        is_half_time = act == 4
        is_climax = act in (5, 6)

        if is_half_time:
            # Act 4: Heavy half-time stomp with gothic organ chords
            for beat in (0, 2):
                bt = t0 + beat * PPQ
                add_note(gtr, 0, bt, PPQ * 2 - 25, root, 118)
                add_note(gtr, 0, bt, PPQ * 2 - 25, root + 7, 112)
                add_note(bass, 1, bt, PPQ * 2 - 25, root - 12, 116)
                add_note(organ, 2, bt, PPQ * 2 - 15, root + 12, 95)
                add_note(organ, 2, bt, PPQ * 2 - 15, root + 16, 90)
                add_note(organ, 2, bt, PPQ * 2 - 15, root + 19, 92)
            add_note(drums, 9, t0, eighth, 36, 122)
            add_note(drums, 9, t0 + PPQ * 2, eighth, 38, 124)
            for beat in range(4):
                add_note(drums, 9, t0 + beat * PPQ, eighth, 51, 82)  # Ride cymbal pulse
        else:
            # Driving syncopated gallop across Acts 1, 2, 3, 5, 6
            for beat in range(4):
                bt = t0 + beat * PPQ
                accent = 118 if beat in (0, 2) else 94
                add_note(gtr, 0, bt, eighth - 10, root, accent)
                add_note(gtr, 0, bt + eighth, sixteenth - 8, root, 86)
                add_note(gtr, 0, bt + eighth + sixteenth, sixteenth - 8, root, 90)
                if beat in (0, 2):
                    add_note(gtr, 0, bt, eighth - 10, root + 7, accent - 6)

                # Octave-pumping retro bass
                add_note(bass, 1, bt, eighth - 8, root - 12, 112)
                add_note(bass, 1, bt + eighth, eighth - 8, root, 102)

                # Drum groove (double-kick intensity in Act 6)
                add_note(drums, 9, bt, sixteenth, 42 if act < 5 else 46, 86)
                add_note(drums, 9, bt + eighth, sixteenth, 42, 80)
                if beat in (0, 2):
                    add_note(drums, 9, bt, eighth, 36, 120)
                    if act == 6:
                        add_note(drums, 9, bt + eighth, eighth, 36, 112)
                else:
                    add_note(drums, 9, bt, eighth, 38, 122)

            # Snare fill at the end of every 8-bar phrase
            if bar % 8 == 7:
                for step in range(4):
                    add_note(drums, 9, t0 + PPQ * 3 + step * sixteenth, sixteenth - 5, 38, 100 + step * 6)

        # Layer 3: Gothic Organ Harmonic Backing (Acts 2, 5, 6)
        if act in (2, 5, 6):
            octave_shift = 24 if is_climax else 12
            add_note(organ, 2, t0, bar_ticks - 20, root + octave_shift, 88)
            add_note(organ, 2, t0, bar_ticks - 20, root + octave_shift + 7, 84)

        # Layer 4: Bullet-Hell 16th-Note Square-Wave Arpeggios & Boss Melody (Acts 2..6)
        if act >= 2:
            arp_base = root + (24 if is_climax else 12)
            if act in (3, 6):
                # Rapid 16-step bullet-hell arpeggio cascade
                for step in range(16):
                    st = t0 + step * sixteenth
                    deg = PHRYGIAN_DOM[(step + bar) % len(PHRYGIAN_DOM)]
                    vel = 96 if step % 4 == 0 else 78
                    add_note(arp, 3, st, sixteenth - 6, arp_base + deg, vel)
            else:
                # Theatrical syncopated lead motif
                motif = [(0, PPQ + eighth, 0), (PPQ + eighth, eighth, 1), (PPQ * 2, PPQ, 4), (PPQ * 3, PPQ - 15, 7)]
                for offset, dur, deg_idx in motif:
                    deg = PHRYGIAN_DOM[deg_idx]
                    add_note(arp, 3, t0 + offset, dur, arp_base + deg, 104)

    tracks = [
        build_track(meta_events),
        build_track(gtr),
        build_track(bass),
        build_track(organ),
        build_track(arp),
        build_track(drums),
    ]
    header = b"MThd" + struct.pack(">IHHH", 6, 1, len(tracks), PPQ)
    return header + b"".join(tracks)


def main() -> None:
    out_dir = Path("renders")
    out_dir.mkdir(parents=True, exist_ok=True)
    midi_bytes = generate_midi_bytes()
    out_path = out_dir / "fallen_angel_bullet_hell.mid"
    out_path.write_bytes(midi_bytes)
    digest = hashlib.sha256(midi_bytes).hexdigest()
    print(f"Generated {out_path} ({len(midi_bytes)} bytes)")
    print(f"SHA-256: {digest}")


if __name__ == "__main__":
    main()
