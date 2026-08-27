# Game Design Document (GDD): Mythic Realms

## 1. Executive Summary
**Mythic Realms** is a large-scale, 2D open-world Role-Playing Game set in the fictional fantasy world of *Aethelgard*. Players step into the shoes of an unknown adventurer whose destiny is intertwined with the cosmic awakening of the *Astral Crown*. The game seamlessly blends real-time spatial combat, branching narrative dialogue, character progression, faction reputation, layered crafting, and deep open-world exploration.

---

## 2. World Lore & Setting: The Shattered Realms of Aethelgard

### 2.1 Historical Background
Aethelgard was once a unified continent bathed in the celestial light of the Astral Crown. Centuries ago, a cosmic cataclysm shattered the crown, corrupting the land's primal ley-lines and dividing the realm into eight distinct sovereign territories. Ancient guardians fell to corruption, while nomadic tribes, ironclad legions, and mystic conclaves vie for control of the remnants.

### 2.2 The 8 Explorable World Regions
1. **Oakhaven Vale** (*Starting Farmlands & Village*, Danger Lv 1): A serene agricultural valley surrounded by ancient oaks, bustling with novice merchants, local militia, and farming homesteads.
2. **Whispering Woods** (*Primordial Forest*, Danger Lv 5): A dense ancient canopy infected with corrupted flora, predatory wolves, and goblin war bands.
3. **Sunken Mire** (*Poison Marsh & Ruins*, Danger Lv 12): A fetid wetland concealing submerged stone temples, toxic miasma, and deadly bog lurkers.
4. **Frostpeak Crags** (*Glacial Mountain Range*, Danger Lv 20): Treacherous icy ascents buffeted by sub-zero blizzards, inhabited by frost elementals.
5. **Cinderfall Dunes** (*Desert & Sunken Pyramids*, Danger Lv 28): An arid desert concealing ancient tombs, giant burrowing predators, and nomadic bazaars.
6. **Underdeep Caverns** (*Subterranean Mineral Labyrinth*, Danger Lv 35): Bioluminescent caves with precious mineral veins, subterranean rivers, and abyssal fiends.
7. **Ironhold Citadel** (*Fortified Stronghold*, Danger Lv 42): An impenetrable military stronghold defended by armored legionnaires and mechanical siege engines.
8. **Sanctum of the Astral Crown** (*Cosmic Climax Realm*, Danger Lv 50): A floating celestial citadel where reality tears open, home to the climactic confrontation with the Void Sovereign.

---

## 3. Core Gameplay Pillars

### 3.1 Fluid Real-Time Spatial Combat
- **Melee Arc & Cleave Mechanics**: Directional sword strikes, heavy overhead smashes, and 360-degree whirlwind spins.
- **Ranged Projectile Simulation**: Ballistic arrows, fireballs, frost waves, and arcane missiles with piercing and collision hitboxes.
- **Dynamic Status Effects**: Burn (fire damage over time), Freeze (crowd control), Stun (action interrupt), Poison (nature damage over time), and Bleed.
- **Combat Mathematics**: Hyperbolic armor mitigation ($Damage \times \frac{100}{100 + Armor}$), elemental resistances, critical strikes, and physical knockback impulses.

### 3.2 Deep RPG Progression & Talent Trees
- **Level Scaling (Levels 1 to 50)**: Experience curves, automatic base stat scaling, stat point allocation (Strength, Agility, Arcana, Endurance), and milestone unlocks.
- **4 Branching Skill Trees**:
  - *Warrior*: Heavy strikes, whirlwind cleaves, iron skin defense, and health scaling.
  - *Rogue*: Precision critical strikes, attack speed enhancements, and evasive shadow steps.
  - *Mystic*: Elemental pyromancy, frost novas, arcane focus, and cooldown reduction.
  - *Survivalist*: Movement speed, elemental attunements, and health regeneration.

### 3.3 Living Open-World Simulation
- **Day/Night Cycle & Clock**: 24-hour in-game day/night progression altering ambient illumination and visual mood.
- **Dynamic Weather**: Clear, Rain, Thunderstorms, Snow, Blizzards, Sandstorms, and Void Mist.
- **Interactive Environment**: Treasure caches, healing campfires, ancient blessing shrines, waystones, and harvestable mineral/herb nodes.

### 3.4 Economy, Crafting & Merchant Factions
- **Economy & Pricing**: Dynamic supply and demand with faction standing discounts across 6 reputation tiers (*Hated* to *Exalted*).
- **Crafting Stations**: Hand crafting, Blacksmith Forges, Alchemy Labs, and Enchanting Altars.
- **Resource Gathering**: Ore mining, timber harvesting, herb gathering, and rare monster drops.

### 3.5 Branching Dialogue & Multi-Stage Quests
- **Condition-Driven Dialogue**: Tree-structured conversations with conditions checking player level, inventory items, quest stages, and faction reputation.
- **Comprehensive Quest Journal**: 50+ hand-crafted main story and side quests featuring multi-stage objective tracking (Kill, Collect, Explore, Talk, Craft, Defeat Boss).
