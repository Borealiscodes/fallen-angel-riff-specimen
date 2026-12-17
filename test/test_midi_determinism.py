#!/usr/bin/env python3
"""
Deterministic Verification Suite for fallen-angel-riff-specimen
File: test/test_midi_determinism.py
Zero External Dependencies | Verifies byte-identical SMF output & structure
"""

import unittest
from scripts.generate_fallen_angel_riff import generate_midi_bytes


class TestMidiDeterminism(unittest.TestCase):
    def test_byte_identical_generation(self) -> None:
        run1 = generate_midi_bytes()
        run2 = generate_midi_bytes()
        self.assertEqual(run1, run2, "MIDI generator must produce byte-identical output across runs")

    def test_valid_smf_type1_header(self) -> None:
        midi_bytes = generate_midi_bytes()
        self.assertTrue(midi_bytes.startswith(b"MThd\x00\x00\x00\x06\x00\x01\x00\x05"), "Must be a 5-track Type 1 SMF")
        self.assertIn(b"MTrk", midi_bytes, "MIDI output must contain serialized MTrk chunks")
        self.assertGreater(len(midi_bytes), 2048, "Generated 32-bar composition must contain substantial note data")


if __name__ == "__main__":
    unittest.main()
