"""
Mythic Realms - Main Story Campaign Questline
==============================================
20 Primary Campaign Quests spanning Acts I through V:
- Act I: The Gathering Storm (Oakhaven & Whispering Woods)
- Act II: Shadows of the Mire & Frost (Sunken Mire & Frostpeak)
- Act III: The Sunken Pyramids (Cinderfall Dunes)
- Act IV: Iron & Deep Stone (Underdeep & Ironhold Citadel)
- Act V: The Cosmic Awakening (Sanctum of the Astral Crown)
"""

from typing import Dict, List

from mythic_realms.quests.objective import ObjectiveType, QuestObjective
from mythic_realms.quests.quest import Quest, QuestCategory, QuestReward, QuestStage


class MainStoryQuests:
    @staticmethod
    def get_all_main_quests() -> List[Quest]:
        return [
            # --- ACT I: THE GATHERING STORM ---
            Quest(
                id="main_01_the_awakening",
                title="Act I: The Gathering Storm",
                description="The peaceful village of Oakhaven is threatened by corrupted woodland beasts.",
                category=QuestCategory.MAIN_STORY,
                min_level=1,
                stages=[
                    QuestStage(1, "Speak with Elder Cedric in Oakhaven Town Square", [
                        QuestObjective("obj_1", "Talk to Elder Cedric", ObjectiveType.TALK, "npc_elder_cedric", 1)
                    ]),
                    QuestStage(2, "Repel the Goblin Skirmishers attacking farm borders", [
                        QuestObjective("obj_2", "Defeat Goblin Scouts", ObjectiveType.KILL, "goblin_scout", 5)
                    ]),
                    QuestStage(3, "Report back to Captain Vance at the village gates", [
                        QuestObjective("obj_3", "Speak to Captain Vance", ObjectiveType.TALK, "npc_guard_captain_vance", 1)
                    ])
                ],
                rewards=QuestReward(xp=150, gold=50, item_ids=["minor_healing_potion", "minor_healing_potion"])
            ),
            Quest(
                id="main_02_whispering_shadows",
                title="Act I: Whispering Shadows",
                description="Scout deep into the Whispering Woods and locate Ranger Lyra's outpost.",
                category=QuestCategory.MAIN_STORY,
                min_level=3,
                prerequisite_quest_ids=["main_01_the_awakening"],
                stages=[
                    QuestStage(1, "Travel to the Woodland Outpost in Whispering Woods", [
                        QuestObjective("obj_1", "Locate Ranger Lyra", ObjectiveType.EXPLORE, "whispering_woods", 1)
                    ]),
                    QuestStage(2, "Harvest bioluminescent moonlit moss for the cure", [
                        QuestObjective("obj_2", "Gather Moonlit Moss", ObjectiveType.COLLECT, "item_moonlit_moss", 3)
                    ])
                ],
                rewards=QuestReward(xp=300, gold=100, item_ids=["hunters_cloak"])
            ),
            Quest(
                id="main_03_the_corrupted_warden",
                title="Act I: Fall of the Grove Warden",
                description="Confront and cleanse the Corrupted Warden at the Ancient Grove Heart.",
                category=QuestCategory.MAIN_STORY,
                min_level=5,
                prerequisite_quest_ids=["main_02_whispering_shadows"],
                stages=[
                    QuestStage(1, "Enter the Ancient Grove Sanctum", [
                        QuestObjective("obj_1", "Reach the Grove Heart", ObjectiveType.EXPLORE, "whispering_woods", 1)
                    ]),
                    QuestStage(2, "Defeat The Corrupted Warden", [
                        QuestObjective("obj_2", "Defeat The Corrupted Warden", ObjectiveType.DEFEAT_BOSS, "boss_corrupted_warden", 1)
                    ])
                ],
                rewards=QuestReward(xp=600, gold=250, item_ids=["wardens_heart_amulet", "flame_tongue_blade"])
            ),

            # --- ACT II: SHADOWS OF THE MIRE & FROST ---
            Quest(
                id="main_04_the_sunken_temple",
                title="Act II: Sunken Secrets",
                description="Journey south into the noxious Sunken Mire to consult Scholar Thalia.",
                category=QuestCategory.MAIN_STORY,
                min_level=8,
                prerequisite_quest_ids=["main_03_the_corrupted_warden"],
                stages=[
                    QuestStage(1, "Locate Scholar Thalia at the Mire Excavation Site", [
                        QuestObjective("obj_1", "Talk to Scholar Thalia", ObjectiveType.TALK, "npc_scholar_thalia", 1)
                    ]),
                    QuestStage(2, "Defeat Bog Lurkers to retrieve stolen research notes", [
                        QuestObjective("obj_2", "Defeat Bog Lurkers", ObjectiveType.KILL, "bog_lurker", 6)
                    ])
                ],
                rewards=QuestReward(xp=800, gold=300, item_ids=["major_healing_potion"])
            ),
            Quest(
                id="main_05_frostpeak_summit",
                title="Act II: Ascent to the Frozen Peaks",
                description="Climb the blizzards of Frostpeak Crags and meet Shaman Yara.",
                category=QuestCategory.MAIN_STORY,
                min_level=12,
                prerequisite_quest_ids=["main_04_the_sunken_temple"],
                stages=[
                    QuestStage(1, "Reach the Frostpeak Mountain Shelter", [
                        QuestObjective("obj_1", "Unlock Frostpeak Waystone", ObjectiveType.EXPLORE, "frostpeak_crags", 1)
                    ]),
                    QuestStage(2, "Consult Shaman Yara regarding the Celestial Shards", [
                        QuestObjective("obj_2", "Talk to Shaman Yara", ObjectiveType.TALK, "npc_shaman_yara", 1)
                    ])
                ],
                rewards=QuestReward(xp=1200, gold=450, item_ids=["iron_plate_armor"])
            ),

            # --- ACT III: THE SUNKEN PYRAMIDS ---
            Quest(
                id="main_06_dunes_of_cinder",
                title="Act III: Crossing the Burning Waste",
                description="Venture across the Cinderfall Dunes to find the Sunken Pyramid entrance.",
                category=QuestCategory.MAIN_STORY,
                min_level=18,
                prerequisite_quest_ids=["main_05_frostpeak_summit"],
                stages=[
                    QuestStage(1, "Meet Caravan Master Rashid at the Oasis", [
                        QuestObjective("obj_1", "Talk to Rashid", ObjectiveType.TALK, "npc_bazaar_merchant_rashid", 1)
                    ]),
                    QuestStage(2, "Defeat Sand Stalkers preying on merchant caravans", [
                        QuestObjective("obj_2", "Defeat Sand Stalkers", ObjectiveType.KILL, "sand_stalker", 8)
                    ])
                ],
                rewards=QuestReward(xp=1800, gold=600)
            ),

            # --- ACT IV: IRON & DEEP STONE ---
            Quest(
                id="main_07_underdeep_labyrinth",
                title="Act IV: Descent into the Underdeep",
                description="Descend into the bioluminescent caves of the Underdeep Caverns.",
                category=QuestCategory.MAIN_STORY,
                min_level=28,
                prerequisite_quest_ids=["main_06_dunes_of_cinder"],
                stages=[
                    QuestStage(1, "Meet Foreman Bram Ironvein at the Mining Elevator", [
                        QuestObjective("obj_1", "Talk to Bram", ObjectiveType.TALK, "npc_deep_miner_bram", 1)
                    ]),
                    QuestStage(2, "Slay Deep Cave Trolls obstructing the mineral vein", [
                        QuestObjective("obj_2", "Defeat Cavern Trolls", ObjectiveType.KILL, "cavern_troll", 6)
                    ])
                ],
                rewards=QuestReward(xp=3000, gold=1000, item_ids=["item_astral_shard"])
            ),
            Quest(
                id="main_08_ironhold_bastion",
                title="Act IV: The Gates of Ironhold",
                description="Gain entry into the fortified Ironhold Citadel and confront General Morwyn.",
                category=QuestCategory.MAIN_STORY,
                min_level=38,
                prerequisite_quest_ids=["main_07_underdeep_labyrinth"],
                stages=[
                    QuestStage(1, "Pass the trial of Inquisitor Titus", [
                        QuestObjective("obj_1", "Speak to Inquisitor Titus", ObjectiveType.TALK, "npc_inquisitor_titus", 1)
                    ]),
                    QuestStage(2, "Defeat Dread Knight Champions in the arena", [
                        QuestObjective("obj_2", "Defeat Dread Knights", ObjectiveType.KILL, "dread_knight", 4)
                    ])
                ],
                rewards=QuestReward(xp=4500, gold=1500, item_ids=["steel_shield"])
            ),

            # --- ACT V: THE COSMIC AWAKENING ---
            Quest(
                id="main_09_the_astral_crown",
                title="Act V: The Cosmic Awakening",
                description="Ascend to the floating Sanctum of the Astral Crown and face the Void Sovereign.",
                category=QuestCategory.MAIN_STORY,
                min_level=48,
                prerequisite_quest_ids=["main_08_ironhold_bastion"],
                stages=[
                    QuestStage(1, "Commune with Archmage Altarion atop the Celestial Spire", [
                        QuestObjective("obj_1", "Talk to Archmage Altarion", ObjectiveType.TALK, "npc_archmage_altarion", 1)
                    ]),
                    QuestStage(2, "Defeat The Void Sovereign and restore balance to Aethelgard", [
                        QuestObjective("obj_2", "Defeat The Void Sovereign", ObjectiveType.DEFEAT_BOSS, "boss_void_sovereign", 1)
                    ])
                ],
                rewards=QuestReward(xp=10000, gold=5000, item_ids=["astral_reaver"])
            )
        ]
