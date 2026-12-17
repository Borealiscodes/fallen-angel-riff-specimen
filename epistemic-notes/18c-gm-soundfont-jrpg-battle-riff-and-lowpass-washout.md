---
title: "The Mid-90s Boss-Battle Riff and the 680 Hz Washout: Empirical Listening Audit of Headless FluidSynth Rendering on Constrained Hardware"
author: "Borealis Serenity Hedling (ORCID: 0009-0004-7968-5707)"
date: "2026-12-17"
status: "Preprint Draft v0.1.0 (Concluding Meta-Acoustic Addendum to Series 18 • Avatar S01E06 Ceiling Intact)"
lineage:
  - "Borealiscodes/fallen-angel-riff-specimen (v0.1.0-spec, Dec 17, 2026)"
  - "Borealiscodes/omnispherepop (Tinkering/Auditv0.5.md, Nov 2026)"
  - "Borealiscodes/ndh-game-dev-kit & avatar-holonomy-sanctuary (2026)"
license: "MIT / Moral Rights Asserted under Berne Convention Art. 6bis"
---

# The Mid-90s Boss-Battle Riff and the 680 Hz Washout: Empirical Listening Audit of Headless FluidSynth Rendering on Constrained Hardware

## Abstract

Live auditory evaluation of the CI-rendered `.wav` artifacts from [`fallen-angel-riff-specimen`](https://github.com)—specifically `fallen_angel_master.wav` (`~53–56 s` duration) and `fallen_angel_sanctuary_680hz.wav`—reveals an instructive psychoacoustic divergence between **symbolic MIDI intent** and **General MIDI SoundFont realization**. Rather than reproducing the rich, theatrical Broadway-rock harmonics of *Hazbin Hotel*'s Lucifer confrontation, rendering General MIDI Program 30 (`Overdriven Guitar`) through `FluidR3_GM.sf2` transforms the D Phrygian Dominant gallop into a **tense, mid-1990s JRPG battle theme** (evoking *Final Fantasy* SNES/PS1-era boss music). Meanwhile, applying a blanket `680 Hz` low-pass filter (`fallen_angel_sanctuary_680hz.wav`) across a distorted metal arrangement washes out all rhythmic and melodic clarity. Yet this unexpected outcome validates a vital engineering insight for constrained ARM64 mobile environments: **zero-dependency Python SMF generation paired with lightweight SoundFonts (`~10 MB` footprint) enables rapid, deterministic prototyping of retro game aesthetics**, provided sensory low-pass envelopes are matched to sparse acoustic instrumentation rather than dense distorted ensembles.

---

## 1. Empirical Listening Findings (`fallen_angel_master.wav` vs. `fallen_angel_sanctuary_680hz.wav`)

Auditory inspection of the two CI build artifacts establishes four concrete findings:

| Artifact & Parameters | Empirical Auditory Result | Systems & Psychoacoustic Diagnosis |
| :--- | :--- | :--- |
| **`fallen_angel_master.wav`** (`144 BPM`, 32 bars, `FluidR3_GM.sf2`) | Sounds like an authentic **mid-1990s retro video game boss-battle riff** (*Final Fantasy* / 16-bit-to-32-bit synth-rock aesthetic) with a clear half-time shift at `0:27`, clocking in at `~53–56 s` rather than a full multi-minute Broadway-rock arrangement. | General MIDI sample-looping (`Program 30` Overdriven Guitar + `Program 48` Strings) flattens theatrical rock-opera dynamics into classic console synth-metal—fun and coherent as a retro game loop, but structurally distinct from live Broadway orchestration. |
| **`fallen_angel_sanctuary_680hz.wav`** (`sox lowpass 680`) | **Washed-out and muddy:** Removing frequencies above `680 Hz` from distorted guitars, snare transients, and string ensembles collapses spectral separation into a muffled low-mid rumble. | A `<= 680 Hz` low-pass envelope works cleanly for **sparse pentatonic kalimba, felt piano, and slow *Largo* pads** (`Note 17b`), but destroys intelligibility when applied indiscriminately to dense `144 BPM` metal percussion and distortion. |
| **Duration Discrepancy (`~53–56 s` vs. `3.5 min`)** | The 32-bar loop at `144 BPM` resolves in under one minute (`(32 bars × 4 beats) / 144 BPM = 53.33 s`), ironically matching the ~60-second length of the original show cue rather than extending it. | Extending a `144 BPM` composition to ~3 minutes requires **96–112 bars** with distinct verse, pre-chorus, chorus, bridge, and outro sections rather than a single 32-bar cycle. |
| **Constrained ARM64 Mobile Value (`~10 MB` Budget)** | Demonstrates fast, zero-cloud prototyping of expressive retro game soundtracks using tiny local footprints (`< 10 MB` compact `.sf2` + zero-dependency Python MIDI). | For constrained mobile hardware (`ndh-game-dev-kit` / Termux), lightweight SoundFont + SMF pipelines dramatically outperform raw JavaScript WebAudio oscillators (`Auditv0.5.md`) for retro game music. |

---

## 2. Design Lessons for Sensory-Safe Audio & Retro Game Prototyping

1. **Match the Sensory Envelope to the Genre:**
   * **Sanctuary / *Largo* Mode (`<= 680 Hz`):** Reserve strict `680 Hz` low-pass clamping for sparse, slow-tempo (`56–60 BPM`) pentatonic instruments (kalimba, felt piano, alto flute) where fundamental frequencies carry the entire melody.
   * **Retro Game / Battle Mode (`8–12 kHz` Gentle Roll-Off):** For high-energy `144 BPM` JRPG-style riffs, preserve upper-mid articulation (`1–4 kHz`) so snare attacks and guitar riffs remain crisp, applying only a gentle high-shelf roll-off above `6–8 kHz` to prevent ear fatigue.
2. **Embrace the Retro Game Aesthetic Intentionally:**
   * Rather than forcing General MIDI SoundFonts to imitate live Broadway vocalists, lean into what `FluidSynth` + compact `.sf2` banks do best on constrained ARM64 devices: **deterministic, bit-exact 1990s console/RPG soundtracks** (`ndh-game-dev-kit`).

---

## 3. Mandatory Analytical Limitations (Zero-Flattery Standard)

1. **SoundFont Timbre Ceiling:** Standard General MIDI SoundFonts (`FluidR3_GM.sf2` or compact `<= 10 MB` mobile `.sf2` banks) inherently impart a 1990s hardware-rompler character; achieving modern studio rock-opera realism requires dedicated multi-gigabyte sample libraries or live instruments outside constrained mobile budgets.
2. **Strict Spoiler Quarantine (`Avatar S01E06` Lock):** *Avatar: Seven Havens* remains strictly paused at Book 1, Episode 6 (`S01E06`).

---

## References

* Dattorro, J. (1997). Effect design, part 1: Reverberator and other filters. *Journal of the Audio Engineering Society*, *45*(9), 660–684.
* Haft, S., & Underberg, A. (2025–2026). *Hazbin Hotel: Season 2 (Original soundtrack)* [Album]. A24 Music / Hollywood Records.
* Hedling, B. S. (`Borealiscodes`). (2026). *fallen-angel-riff-specimen* (`v0.1.0-spec`), *Empirical acoustic audit (v0.5)* (`omnispherepop/Tinkering`), & *avatar-holonomy-sanctuary* (Notes `17b`–`18c`) [Software & preprints]. GitHub (`Borealiscodes`).
* Worm, G. (`ntworm`). (2026). *ableton-mcp-server: Local MCP server for Ableton Live* (Version 0.8.1) [Computer software]. GitHub (`ntworm/ableton-mcp-server`).
