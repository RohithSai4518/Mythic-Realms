# Known Limitations & Enhancement Roadmap: Mythic Realms

## 1. Known Architectural Scope & Limitations
1. **Rendering Backend**: The standard visual front-end uses a fast Tkinter Canvas viewport for zero-dependency cross-platform desktop execution. On low-end systems with software X11, frame rates may vary if particle count exceeds 500.
2. **Audio Output**: The audio synthesizer generates procedural PCM WAV buffers in memory. For hardware audio output, Python's built-in `winsound` (Windows) or an external mixer can be attached to the `AudioManager`.
3. **Multiplayer**: Mythic Realms is currently architected as a single-player open-world RPG with deterministic state serialization.

---

## 2. Future Enhancement Roadmap

### Phase A: Additional World Content
- [ ] Implement additional regional dungeons in *Cinderfall Dunes* and *Frostpeak Crags*.
- [ ] Add 30 additional secondary side quests involving faction bounty boards.
- [ ] Introduce Mounts and Fast-Travel Caravans between major capitals.

### Phase B: Advanced Gameplay Systems
- [ ] Enchanting Socket system allowing gems to be slotted into weapons and armor.
- [ ] Dynamic Weather gameplay impacts (e.g. wet targets take +25% lightning shock damage).
- [ ] Companion Pet system with pet AI behavior trees.

### Phase C: Advanced Visuals & Tooling
- [ ] Optional Hardware-Accelerated OpenGL / SDL2 rendering backend.
- [ ] Graphical in-game Map Editor tool for visual tile painting.
- [ ] Localized translations for multiple languages via JSON string catalogues.
