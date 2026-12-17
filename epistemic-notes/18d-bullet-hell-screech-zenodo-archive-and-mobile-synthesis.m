---
title: "The 30-Megabyte Screech: Early-90s Bullet-Hell Escalation, Zenodo Archival Packaging, and WebSynth vs. WAV Trade-Offs on Constrained Mobile Hardware"
author: "Borealis Serenity Hedling (ORCID: 0009-0004-7968-5707)"
date: "2026-12-17"
status: "Preprint Draft v0.1.0 (Concluding Audit of Series 18 • Avatar S01E06 Ceiling Intact)"
lineage:
  - "Borealiscodes/fallen-angel-riff-specimen (v0.1.0–v0.2.0, Dec 17, 2026)"
  - "Borealiscodes/omnispherepop & NonDual-Audio-Preprint-Studio (2026)"
  - "Flyxion (@standardgalactic), Intelligence as Structural Compression (2026)"
  - "Borealiscodes/avatar-holonomy-sanctuary (Notes 18–18d, Dec 2026)"
license: "MIT / Moral Rights Asserted under Berne Convention Art. 6bis"
---

# The 30-Megabyte Screech: Early-90s Bullet-Hell Escalation, Zenodo Archival Packaging, and WebSynth vs. WAV Trade-Offs on Constrained Mobile Hardware

## Abstract

Iterating `fallen-angel-riff-specimen` from a 53-second loop (`v0.1.0`) to a 96-bar (`160.0 s`) 6-track composition (`v0.2.0`) successfully captured an ever-escalating, panicked **early-1990s bullet-hell boss-battle aesthetic**. Empirical playback confirms that while the square-wave lead (`GM Program 80`) turns generic and **screeches at upper-octave peaks** in Acts 5 and 6, the piece stands as a compelling work of deterministic experimental music. At the same time, rendering 160 seconds of stereo `48 kHz` uncompressed PCM audio produced a **`30+ MB` `.wav` file**—exposing a sharp storage and bandwidth constraint for ARM64 mobile workflows and motivating an external **Zenodo deposit** packaging the four Series 18 epistemic notes (`18`–`18d`) alongside all three rendered audio specimens. Comparing **traditional physical/subtractive synthesis**, **symbolic musicological decomposition**, and **AI-assisted composition**, this concluding note (`18d`) evaluates why **hybrid WebAudio synthesis** outperforms raw `.wav` rendering on constrained mobile devices, and why rapid, imperfect prototypes remain indispensable tools for learning and creative agency.

---

## 1. Empirical Listening & Storage Audit (`v0.2.0` Render)

Auditory and file-system inspection of `fallen_angel_bullet_hell_master.wav` reveals two concrete realities:

1. **Aesthetic Result (Panicked Early-90s Boss Escalation):**
   * Layering D Phrygian Dominant power-chord gallops, gothic pipe organ, half-time breakdowns, and 16th-note square-wave arpeggios produces an authentic, high-tension **early-90s arcade/console boss-battle trajectory**.
   * **The "Screech" Failure Mode:** In Acts 5 and 6 (`bars 64–95`), shifting the square-wave lead (`Program 80`) up two octaves (`root + 24`) without dynamic velocity tapering or harmonic smoothing creates piercing, generic upper-register screeches—confirming once again that disembodied MIDI scripts require human ear-first refinement.
2. **The `30+ MB` Uncompressed `.wav` Bottleneck:**
   * A stereo `48 kHz / 16-bit` PCM `.wav` file consumes `48,000 × 2 channels × 2 bytes = 192,000 bytes/sec`, turning a `160-second` track into **`~30.72 MB`**.
   * Committing multiple `30+ MB` binary `.wav` files directly to GitHub bloats repository history and exhausts constrained mobile storage. Packaging the four Series 18 markdown preprints (`18`, `18b`, `18c`, `18d`) together with the three `.wav` specimens (`fallen_angel_master.wav`, `fallen_angel_sanctuary_680hz.wav`, and `fallen_angel_bullet_hell_master.wav`) into a **Zenodo archival record** preserves immutable DOI provenance without bloating Git.

---

## 2. Three Paradigms in Computational Musicology

Comparing how we arrived at these specimens clarifies the distinct roles of three musical engineering approaches:

| Paradigm | Core Mechanism | Strengths | Failure Modes & Limits |
| :--- | :--- | :--- | :--- |
| **1. Traditional Synthesis** (Subtractive, FM, Modal, Wavetable) | Generates audio waveforms directly from oscillators, filters, and physical equations (Smith, 2010). | Zero sample-library footprint (`< 50 KB` code); infinite real-time parameter control on mobile browsers. | Requires careful psychoacoustic tuning; naïve parameters produce `"dying whale"` glides or harsh digital screeches (`Auditv0.5.md`). |
| **2. Symbolic Decomposition** (MIR & Algorithmic MIDI) | Abstracts musical grammar—scales, syncopated rhythms, tempo arcs—into discrete symbolic events (`SMF` / MIDI) without touching raw audio (Müller, 2015). | 100% copyright-safe, zero voice cloning, deterministic (`SHA-256` verifiable), tiny file size (`~15 KB` MIDI). | Depends entirely on downstream SoundFonts or synths for timbral realism; cannot capture human vocal emotion. |
| **3. AI-Assisted Musicology** (LLM + Offline Diagnostics) | Uses LLMs to hypothesize structural patterns and Python spectral tools (`analyze_mix`) to audit loudness/masking. | Accelerates cross-domain exploration (e.g., translating Broadway rock tension into D Phrygian Dominant gallops) for neurodivergent creators. | Disembodied LLMs cannot hear upper-octave square-wave screeches or replace lived human musical intuition. |

---

## 3. Constrained Mobile Hardware: Why Hybrid WebSynth Outperforms Raw `.wav` Rendering

On an ARM64 mobile device (Termux / mobile browser), generating `30+ MB` `.wav` files via `FluidSynth` and `100+ MB` `.sf2` SoundFonts is feasible in cloud CI (`GitHub Actions`), but heavy for local mobile execution. A **hybrid architecture** offers a far cleaner path:

1. **Symbolic MIDI/JSON Score (`~15 KB`) + Real-Time WebAudio Synth (`~20 KB`):** Instead of storing `30 MB` static `.wav` files, store the deterministic Python/JSON score (`< 20 KB`) and render it live in the browser via WebAudio—using **band-limited square/triangle oscillators**, **register-aware velocity scaling** (attenuating gain above `880 Hz` so high notes never screech), and **subtle stereo delay** in place of heavy convolution buffers.
2. **Offline CI `.wav` / `.ogg` Renders Strictly for Archival Snapshots:** Use GitHub Actions + `FluidSynth` (compressed to transparent `Ogg Vorbis` or `FLAC` at `~2–4 MB` for daily listening, reserving full `30 MB` `.wav` files for permanent **Zenodo** deposits).

---

## 4. Why Rapid, Imperfect Prototypes Still Matter

Even though `fallen_angel_bullet_hell_master.wav` screeches in its upper octaves and never replicates live Broadway rock-opera vocals, building it across two iterations (`v0.1.0` $\to$ `v0.2.0`) delivered concrete epistemic and creative value:
* **Falsification Through Listening:** You cannot discover that a `680 Hz` low-pass filter washes out metal (`v0.1.0`) or that a `+24` semitone square lead screeches (`v0.2.0`) until you actually render and hear the audio.
* **Sovereign Creative Agency:** For a neurodivergent, trauma-impacted creator, turning an inspiring 60-second show moment into a working, deterministic, open-source musical experiment—without stealing copyrighted masters or relying on black-box commercial music generators—transforms passive media consumption into active technical mastery.

---

## 5. Mandatory Analytical Limitations (Zero-Flattery Standard)

1. **Timbral Ceiling of General MIDI & Simple WebAudio:** Neither `FluidR3_GM.sf2` nor lightweight browser oscillators can replicate the nuanced vocal grit, breath, and orchestral warmth of human studio performers; these prototypes remain structural and retro-game explorations.
2. **Strict Spoiler Quarantine (`Avatar S01E06` Lock):** *Avatar: Seven Havens* remains strictly paused at Book 1, Episode 6 (`S01E06`).

---

## References

* Flyxion (`@standardgalactic`). (2026). *Intelligence as structural compression* & *The preservation of heterogeneity* [Preprints]. Independent Research Archive.
* Haft, S., & Underberg, A. (2025–2026). *Hazbin Hotel: Season 2 (Original soundtrack)* [Album]. A24 Music / Hollywood Records.
* Hedling, B. S. (`Borealiscodes`). (2026). *fallen-angel-riff-specimen* (`v0.1.0`–`v0.2.0`), *Empirical acoustic audit (v0.5)* (`omnispherepop/Tinkering`), & *avatar-holonomy-sanctuary* (Notes `18`–`18d`) [Software & preprints]. GitHub (`Borealiscodes`).
* Müller, M. (2015). *Fundamentals of music processing: Audio, analysis, algorithms, applications*. Springer.
* Smith, J. O. (2010). *Physical audio signal processing: For virtual musical instruments and audio effects*. W3K Publishing.
