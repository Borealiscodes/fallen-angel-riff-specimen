# 🎸 fallen-angel-riff-specimen

> ### 🚧 UNDER CONSTRUCTION — DETERMINISTIC SYMBOLIC SPECIMEN (`v0.1.0-spec`) ⏸️🎼
> **Status:** Architectural Blueprint & Zero-Dependency MIDI Generator (`Offline-Only` • `Zero Audio Scraping` • `Zero Voice Cloning`)  
> **Ethical & Epistemic Boundary:** **AI does not create or possess embodied human experience.** Studying how human art moves the nervous system—and translating abstract musical grammar (tempo, modal intervals, syncopated rhythm) into original, deterministic MIDI—is fundamentally distinct from scraping copyrighted masters or cloning human performers.

**Symbolic Structural Decomposition and Deterministic Composition Specimen Inspired by Theatrical Rock-Opera Dynamics**

---

## 🌌 Epistemic & Ethical Charter

When a neurodivergent, trauma-impacted creator explores why a brief ~60-second musical confrontation—such as Lucifer Morningstar's heavy rock/metal entrance in *Hazbin Hotel* Season 2, Episode 5 ("Silenced" / *"Vox Populi"*)—cuts through with immediate somatic energy, two very different computational paths exist:

1. **Extractive Neural Extension (Rejected):** Feeding copyrighted master recordings into black-box diffusion models or neural voice-conversion tools to clone an actor's singing voice or extrapolate raw audio waveforms.
2. **Symbolic Structural Decomposition (This Specimen):** Analyzing the underlying musical grammar—**D Phrygian Dominant / Harmonic Minor intervals, syncopated gallop rhythms, half-time breakdowns, and tension-release arcs**—and writing a **zero-dependency, deterministic Python MIDI generator** to compose an original, purely instrumental homage from scratch.

### Core Boundary Statements
* **Non-Interiority of AI:** Large language models and algorithmic sequencers do not feel wrath, grief, theatrical swagger, or catharsis. They manipulate symbolic structures; lived meaning belongs exclusively to human composers, performers, and listeners.
* **Neurodivergent Analytical Engagement Is Not Scraping:** Using deterministic code and music theory to unpack *why* a rhythmic pocket or harmonic shift regulates or energizes a trauma-impacted nervous system is an act of active human learning and creative agency—not automated content theft.
* **Zero Copyrighted Assets:** This repository distributes zero copyrighted audio stems, lyrics, or MIDI transcriptions of commercial tracks. Every generated sequence is an original composition derived from public music-theory primitives.

---

## 🙏 Full-Stack Lineage & Intellectual Acknowledgements (Berne Convention Art. 6bis)

1. **Artistic & Musical Inspiration (Human Creators):**
   * **Sam Haft**, **Andrew Underberg**, **Vivienne Medrano**, **Jeremy Jordan**, **Christian Borle**, and the SpindleHorse / A24 / Amazon MGM creative teams—for crafting the theatrical rock-opera dynamics in *Hazbin Hotel* Season 2, Episode 5 ("Silenced") that inspired this structural study.
2. **Theoretical & Systems Lineage:**
   * **Flyxion (`@standardgalactic`) (2026):** `omnispherepop`& *Intelligence as Structural Compression* & *The Preservation of Heterogeneity*—grounding the distinction between extractive surface copying and structural abstraction.
   * **Müller, M. (2015) & Humphrey et al. (2013):** Music Information Retrieval (MIR) frameworks separating symbolic musical invariants from raw acoustic waveforms.
3. **Deterministic Software & Audio Pipeline Lineage:**
   * **Gabriel Worm (`ntworm`) (`ableton-mcp-server`, v0.8.1):** Offline deterministic groove/sequence logic and pure-Python spectral/mix diagnostics (`analyze_mix`, `find_frequency_masking`).
   * **Borealiscodes (`ndh-game-dev-kit`, `avatar-holonomy-sanctuary`):** Sensory regulation envelopes (`<= 680 Hz` / safe high-frequency roll-off options), desktop-free `FluidSynth` rendering, and `SHA-256` artifact verification.

---

## 🏗️ Repository Architecture

```text
fallen-angel-riff-specimen/
├── README.md                            # Ethical charter, non-anthropomorphic boundary & lineage
├── CONTRIBUTING.md                      # Zero-scraping, zero-voice-cloning & attribution rules
├── scripts/
│   └── generate_fallen_angel_riff.py    # Zero-dependency Python SMF (Type 1 MIDI) generator
├── renders/                             # Local gitignored .mid / .wav outputs (FluidSynth)
└── test/
    └── test_midi_determinism.py         # Verifies byte-identical MIDI output & SHA-256 hash
```

---

## 🚀 Desktop-Free Execution (Termux / Linux / CI)

```bash
# 1. Generate deterministic 4-act theatrical metal MIDI (zero external dependencies)
python3 scripts/generate_fallen_angel_riff.py

# 2. Optional: Render locally to WAV via FluidSynth with a royalty-free SoundFont (.sf2)
fluidsynth -ni /usr/share/sounds/sf2/FluidR3_GM.sf2 renders/fallen_angel_extended.mid -F renders/fallen_angel_extended.wav -r 48000
```

---

## 📜 License

Released under the **MIT License**, with moral rights and multi-generational provenance asserted under **Article 6bis of the Berne Convention**.
