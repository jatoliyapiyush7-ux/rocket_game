import pygame
import math
import json
import os
import random
import array

# Initialize mixer before pygame.init for crisp low-latency synthesized audio
try:
    pygame.mixer.pre_init(22050, -16, 1, 512)
except Exception:
    pass
pygame.init()

# Virtual Logical Resolution (16:9 Widescreen Arcade Canvas)
VIRTUAL_W, VIRTUAL_H = 1366, 768
RESOLUTIONS = [
    (1280, 720),
    (1366, 768),
    (1600, 900),
    (1920, 1080),
]

root = os.path.dirname(os.path.abspath(__file__))

DEFAULT_PLANETS = [
    {
        "name": "Earth-616",
        "tagline": "The Sacred Timeline — Prime Avengers Hub",
        "orbit": 86,
        "orbit_speed": 0.85,
        "size": 11,
        "color": [58, 162, 245],
        "distance": "Prime Reality (Sector 001)",
        "diameter": "Sam Wilson / Captain America",
        "day": "CRITICAL — Doom Convergence",
        "year": "0.00% Baseline Drift",
        "perk": "+25 Health Repair & Aegis Shield",
        "fact": "The central anchor of the Sacred Timeline, defended by Earth's Mightiest Heroes as Doctor Doom initiates multiversal collapse."
    },
    {
        "name": "Latveria-Prime",
        "tagline": "Victor Von Doom's Sorcery-Tech Citadel",
        "orbit": 124,
        "orbit_speed": 0.68,
        "size": 10,
        "color": [46, 229, 138],
        "distance": "Castle Doom (Balkan Nexus)",
        "diameter": "Victor Von Doom",
        "day": "EXTREME — Arcane Singularity",
        "year": "+14.2% Temporal Distortion",
        "perk": "+40 Vibranium Shard Vault",
        "fact": "Blending dark mystical arts with bleeding-edge armor engineering, Doom's fortress serves as the command engine of the incursion."
    },
    {
        "name": "Earth-828",
        "tagline": "Retro-Futuristic World of the Fantastic Four",
        "orbit": 164,
        "orbit_speed": 0.54,
        "size": 12,
        "color": [86, 198, 255],
        "distance": "Baxter Foundation Universe",
        "diameter": "Reed Richards & Sue Storm",
        "day": "HIGH — Dimensional Breach",
        "year": "-3.8% Quantum Phase Shift",
        "perk": "8s Rapid Repulsor Surge",
        "fact": "Home to Reed Richards' multiversal bridge experiments, pulling the First Family directly into the path of Doctor Doom."
    },
    {
        "name": "Earth-10005",
        "tagline": "Mutant Sanctuary & Xavier's School",
        "orbit": 202,
        "orbit_speed": 0.42,
        "size": 11,
        "color": [245, 194, 66],
        "distance": "X-Mansion Reality",
        "diameter": "Charles Xavier & Magneto",
        "day": "SEVERE — Incursion Collision",
        "year": "+8.9% Chronal Variance",
        "perk": "+15 Health & Score Surge",
        "fact": "A parallel Earth where mutantkind stands united, facing imminent collision with Earth-616 unless the incursion is halted."
    },
    {
        "name": "The Void",
        "tagline": "Wasteland at the End of Time",
        "orbit": 240,
        "orbit_speed": 0.30,
        "size": 15,
        "color": [155, 118, 210],
        "distance": "Temporal Terminus",
        "diameter": "Alioth & Loki's Throne Watch",
        "day": "SEVERE — Pruned Matter Storm",
        "year": "Infinite / Unbound Time",
        "perk": "Reveals All Hidden Void Caches",
        "fact": "Every pruned timeline and fallen hero ends up here beneath the shadow of Alioth, holding key relics to defeat Doom."
    },
    {
        "name": "Earth-928",
        "tagline": "Nueva York — Spider-Society Citadel",
        "orbit": 278,
        "orbit_speed": 0.22,
        "size": 14,
        "color": [235, 78, 98],
        "distance": "Year 2099 Ring Sector",
        "diameter": "Miguel O'Hara",
        "day": "ELEVATED — Canon Disruption",
        "year": "+73.0 Years Forward Lock",
        "perk": "+2x Instant Skill Combo Surge",
        "fact": "Encircled by holographic orbital rings, Spider-Society monitors canon anomalies across the Web of Life and Destiny."
    },
    {
        "name": "Quantum Realm",
        "tagline": "Subatomic Crossroads Beneath Reality",
        "orbit": 312,
        "orbit_speed": 0.16,
        "size": 12,
        "color": [64, 224, 198],
        "distance": "Microverse Axis",
        "diameter": "Scott Lang & Hope van Dyne",
        "day": "HIGH — Probability Storm",
        "year": "Non-Linear Time Flow",
        "perk": "8s Quantum Thruster Speed",
        "fact": "Existing outside standard space-time, the Quantum Realm allows Avengers strike teams to bypass Doom's orbital blockades."
    },
    {
        "name": "Battleworld",
        "tagline": "Patchwork Planet Forged from Fallen Realms",
        "orbit": 346,
        "orbit_speed": 0.11,
        "size": 17,
        "color": [34, 195, 118],
        "distance": "Multiverse Ground Zero",
        "diameter": "God Emperor Doom (Projected)",
        "day": "OMEGA — Reality Collapse",
        "year": "0.00s Convergence Point",
        "perk": "35 Arcane Surge Damage to Enemies",
        "fact": "A fractured super-world assembled from surviving remnants of collided Earths, where the final stand of the Avengers begins."
    }
]

DEFAULT_MISSIONS = [
    {
        "id": 1,
        "title": "Mission 1: Green Vanguard",
        "objective_short": "Defeat 10 Green Enemies",
        "how_to": "Destroy 10 Green Doombots using your Repulsors and Arc-Missiles.",
        "mode": "eliminate",
        "green_target": 10,
        "red_target": 0,
        "max_enemies": 5,
        "spawn_rate": 2.4,
        "time_limit": 0,
        "boss": False,
        "bonus_desc": "Finish with 90%+ Health Integrity",
        "reward_shards": 50
    },
    {
        "id": 2,
        "title": "Mission 2: Crimson & Emerald",
        "objective_short": "Defeat 12 Green Enemies & 5 Red Enemies",
        "how_to": "Eliminate 12 Green Doombots and 5 Red Saboteurs to secure the sector.",
        "mode": "eliminate",
        "green_target": 12,
        "red_target": 5,
        "max_enemies": 6,
        "spawn_rate": 2.1,
        "time_limit": 0,
        "boss": False,
        "bonus_desc": "Finish with 85%+ Health Integrity",
        "reward_shards": 75
    },
    {
        "id": 3,
        "title": "Mission 3: Mutant Alliance",
        "objective_short": "Defeat 14 Green, 6 Red Enemies & Doom Sentinel",
        "how_to": "Clear 14 Green and 6 Red Doombots, then destroy the Doom Sentinel boss.",
        "mode": "eliminate",
        "green_target": 14,
        "red_target": 6,
        "max_enemies": 6,
        "spawn_rate": 2.0,
        "time_limit": 0,
        "boss": True,
        "boss_name": "DOOM SENTINEL ENFORCER",
        "boss_hp": 135,
        "bonus_desc": "Finish with 80%+ Health Integrity",
        "reward_shards": 95
    },
    {
        "id": 4,
        "title": "Mission 4: Void Relic Breach",
        "objective_short": "Defeat 15 Green, 8 Red Enemies & Alioth Dreadnought",
        "how_to": "Defeat 15 Green and 8 Red enemies, then destroy the Alioth Dreadnought.",
        "mode": "eliminate",
        "green_target": 15,
        "red_target": 8,
        "max_enemies": 6,
        "spawn_rate": 1.9,
        "time_limit": 0,
        "boss": True,
        "boss_name": "ALIOTH VOID DREADNOUGHT",
        "boss_hp": 175,
        "bonus_desc": "Collect all 3 Void Anomaly Caches",
        "reward_shards": 120
    },
    {
        "id": 5,
        "title": "Mission 5: Stop Doomsday",
        "objective_short": "Defeat 16 Green, 10 Red Enemies & God Emperor Doom",
        "how_to": "Defeat 16 Green and 10 Red enemies to break Doom's shield, then destroy his Citadel.",
        "mode": "endgame",
        "green_target": 16,
        "red_target": 10,
        "max_enemies": 7,
        "spawn_rate": 1.8,
        "time_limit": 0,
        "boss": True,
        "boss_name": "GOD EMPEROR DOOM CITADEL",
        "boss_hp": 250,
        "bonus_desc": "Achieve a 6x+ Skill Combo during the battle",
        "reward_shards": 150
    }
]


def load_json_or_default(filename, fallback):
    path = os.path.join(root, filename)
    if os.path.exists(path):
        try:
            with open(path, encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, list) and len(data) > 0:
                    merged = []
                    for idx, item in enumerate(data):
                        base = dict(fallback[idx % len(fallback)])
                        if isinstance(item, dict):
                            base.update(item)
                        merged.append(base)
                    return merged
        except Exception:
            pass
    return json.loads(json.dumps(fallback))


planets = load_json_or_default("planets.json", DEFAULT_PLANETS)
for _p in planets:
    if isinstance(_p.get("perk"), str):
        _p["perk"] = _p["perk"].replace("Hull", "Health").replace("HULL", "HEALTH")
# Enforce simplified game mission rules regardless of stale external JSON
missions = json.loads(json.dumps(DEFAULT_MISSIONS))

# Avengers: Doomsday Color Palette (High Contrast)
WHITE = (245, 250, 248)
LIGHT_GREY = (205, 222, 218)
MUTED = (168, 194, 188)
DOOM_GREEN = (48, 238, 148)
EMERALD_DARK = (14, 52, 36)
STARK_GOLD = (252, 204, 72)
STARK_RED = (232, 64, 78)
ARC_BLUE = (78, 218, 255)
VOID_PURPLE = (182, 126, 255)
BG = (4, 10, 13)
PANEL = (9, 20, 22)
PANEL_ALT = (14, 30, 32)
BORDER = (38, 86, 78)

# Clear Typography Hierarchy
font_hero = pygame.font.SysFont("segoeui", 44, True)
font_title = pygame.font.SysFont("segoeui", 28, True)
font_h2 = pygame.font.SysFont("segoeui", 20, True)
font_btn = pygame.font.SysFont("segoeui", 17, True)
font_body = pygame.font.SysFont("segoeui", 15)
font_small = pygame.font.SysFont("segoeui", 13)
font_tiny = pygame.font.SysFont("segoeui", 12, True)

# Full-Screen Arcade Playfield
HUD_TOP_H = 54
area = pygame.Rect(10, HUD_TOP_H + 6, VIRTUAL_W - 20, VIRTUAL_H - HUD_TOP_H - 16)
singularity = pygame.Vector2(area.center)

# Default Keybindings (Rebindable in Settings)
DEFAULT_CONTROLS = {
    "thrust": pygame.K_w,
    "brake": pygame.K_s,
    "left": pygame.K_a,
    "right": pygame.K_d,
    "boost": pygame.K_LSHIFT,
    "fire": pygame.K_SPACE,
    "missile": pygame.K_e,
    "ultimate": pygame.K_q,
    "hangar": pygame.K_b,
    "warp": pygame.K_n,
}

CONTROL_LABELS = {
    "thrust": "Main Thrusters",
    "brake": "Reverse Thrusters",
    "left": "Turn Port (Left)",
    "right": "Turn Starboard (Right)",
    "boost": "Afterburner Boost",
    "fire": "Fire Repulsors",
    "missile": "Launch Homing Missiles",
    "ultimate": "Avengers Ultimate Ability",
    "hangar": "Open Starfighter Hangar",
    "warp": "Next Mission",
}

DIFFICULTIES = [
    {"key": "recruit", "name": "RECRUIT", "enemy_hp": 0.80, "enemy_dmg": 0.75, "spawn_mult": 1.15, "score_mult": 0.85, "desc": "Forgiving enemy damage & relaxed incursion pace."},
    {"key": "avenger", "name": "AVENGER", "enemy_hp": 1.00, "enemy_dmg": 1.00, "spawn_mult": 1.00, "score_mult": 1.00, "desc": "Balanced arcade action — recommended tactical challenge."},
    {"key": "omega",   "name": "OMEGA",   "enemy_hp": 1.25, "enemy_dmg": 1.25, "spawn_mult": 0.85, "score_mult": 1.35, "desc": "Aggressive Doombots, tougher armor & +35% score bonus."},
]

SHIP_CLASSES = [
    {
        "key": "stark",
        "name": "MARK LXXXV ROCKET",
        "role": "TACTICAL INTERCEPTOR",
        "short_desc": "Balanced interceptor with piercing RT-Beam every 5th shot.",
        "ult_name": "UNIBEAM NOVA SURGE",
        "primary": STARK_RED,
        "trim": STARK_GOLD,
        "cockpit": ARC_BLUE,
        "speed_mult": 1.05,
        "turn_mult": 1.08,
        "hull_mult": 1.00,
        "tether_mult": 1.05,
        "unlock_req": None,
    },
    {
        "key": "strange",
        "name": "SANCTUM ASTRAL DART",
        "role": "REALITY WEAVER",
        "short_desc": "Fast interceptor with improved agility and ricochet bolts.",
        "ult_name": "CRIMSON BANDS TIME-STOP",
        "primary": (30, 122, 86),
        "trim": STARK_GOLD,
        "cockpit": DOOM_GREEN,
        "speed_mult": 1.16,
        "turn_mult": 1.25,
        "hull_mult": 0.95,
        "tether_mult": 1.40,
        "unlock_req": None,
    },
    {
        "key": "thor",
        "name": "STORMBREAKER SKIFF",
        "role": "ASGARDIAN VANGUARD",
        "short_desc": "Heavy armored vanguard firing chain-lightning arc cannons.",
        "ult_name": "BIFROST TEMPEST + HEALTH RESTORE",
        "primary": (59, 86, 117),
        "trim": ARC_BLUE,
        "cockpit": STARK_GOLD,
        "speed_mult": 0.98,
        "turn_mult": 0.98,
        "hull_mult": 1.40,
        "tether_mult": 1.00,
        "unlock_req": None,
    },
    {
        "key": "omega_prime",
        "name": "IRON-SORCERER MK-OMEGA",
        "role": "APEX PRESTIGE PROTOTYPE",
        "short_desc": "Apex fusion prototype with arcane chain-bolts & boss damage.",
        "ult_name": "MULTIVERSE CONVERGENCE BLAST",
        "primary": (122, 54, 186),
        "trim": STARK_GOLD,
        "cockpit": DOOM_GREEN,
        "speed_mult": 1.18,
        "turn_mult": 1.20,
        "hull_mult": 1.25,
        "tether_mult": 1.30,
        "unlock_req": "Complete Game or reach 6,000 Career Score",
    },
]

ACHIEVEMENTS_DEF = [
    {"id": "first_blood",    "title": "First Blood",         "desc": "Defeat your first Doombot interceptor.",         "icon": "⚔"},
    {"id": "slayer_25",      "title": "Doombot Slayer",      "desc": "Eliminate 25 Doombots across missions.",         "icon": "★"},
    {"id": "slayer_100",     "title": "Army of One",         "desc": "Eliminate 100 Doombots across your career.",     "icon": "♛"},
    {"id": "flawless",       "title": "Untouchable Avenger", "desc": "Complete any mission without losing Health.",    "icon": "🛡"},
    {"id": "combo_8",        "title": "Combo Virtuoso",      "desc": "Reach an 8x skill combo multiplier.",            "icon": "⚡"},
    {"id": "combo_12",       "title": "Multiverse Legend",   "desc": "Reach the maximum 12x skill combo.",             "icon": "✦"},
    {"id": "all_realities",  "title": "Reality Anchor",      "desc": "Stabilize all 8 Multiverse worlds in one run.",  "icon": "🌐"},
    {"id": "cache_hunter",   "title": "Void Treasure Hunter","desc": "Discover 5 Hidden Anomaly Caches.",              "icon": "◈"},
    {"id": "max_upgrade",    "title": "Fully Overclocked",   "desc": "Upgrade any Stark Tech system to Level 5.",      "icon": "⚙"},
    {"id": "doom_slayer",    "title": "God-Emperor's Fall",  "desc": "Defeat Doctor Doom's Citadel Dreadnought.",      "icon": "☠"},
    {"id": "fleet_cmd",      "title": "Fleet Commander",     "desc": "Unlock every Starfighter class in the Hangar.",  "icon": "🚀"},
    {"id": "campaign_clear", "title": "Endgame Victor",      "desc": "Complete all 5 Avengers: Doomsday Missions.",    "icon": "🏆"},
]


# =====================================================================
# PERSISTENT JSON SAVE SYSTEM
# =====================================================================
def get_save_path():
    home = os.path.expanduser("~")
    if home and os.path.isdir(home) and os.access(home, os.W_OK):
        return os.path.join(home, ".avengers_doomsday_save.json")
    return os.path.join(root, "save_data.json")


SAVE_PATH = get_save_path()


def default_save_data():
    return {
        "version": 4,
        "career_score": 0,
        "total_kills": 0,
        "highest_combo": 1,
        "caches_found": 0,
        "shards": 50,
        "unlocked_missions": 1,
        "completed_missions": [],
        "mission_records": {},
        "unlocked_ships": ["stark", "strange", "thor"],
        "selected_ship": 0,
        "upgrades": {"repulsor": 1, "missile": 1, "hull": 1, "tether": 1},
        "achievements": [],
        "settings": {
            "display_mode": "windowed",
            "res_index": 1,
            "master_vol": 0.85,
            "music_vol": 0.45,
            "sfx_vol": 0.80,
            "muted": False,
            "difficulty_idx": 1,
            "screen_shake": True,
            "particles": True,
            "labels": True,
            "controls": dict(DEFAULT_CONTROLS),
        }
    }


def load_save_data():
    base = default_save_data()
    if not os.path.exists(SAVE_PATH):
        return base
    try:
        with open(SAVE_PATH, "r", encoding="utf-8") as f:
            raw = json.load(f)
        if not isinstance(raw, dict):
            return base
        for k, v in base.items():
            if k == "settings" and isinstance(raw.get("settings"), dict):
                for sk, sv in base["settings"].items():
                    if sk == "controls" and isinstance(raw["settings"].get("controls"), dict):
                        ctrl = dict(DEFAULT_CONTROLS)
                        for ck, cv in raw["settings"]["controls"].items():
                            if ck in ctrl and isinstance(cv, int):
                                ctrl[ck] = cv
                        base["settings"]["controls"] = ctrl
                    elif sk in raw["settings"]:
                        base["settings"][sk] = raw["settings"][sk]
            elif k == "upgrades" and isinstance(raw.get("upgrades"), dict):
                for uk in base["upgrades"]:
                    if uk in raw["upgrades"] and isinstance(raw["upgrades"][uk], int):
                        base["upgrades"][uk] = max(1, min(5, raw["upgrades"][uk]))
            elif k in raw and type(raw[k]) is type(v):
                base[k] = raw[k]
    except Exception:
        return base
    return base


def write_save_data(data):
    try:
        tmp_path = SAVE_PATH + ".tmp"
        with open(tmp_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
        os.replace(tmp_path, SAVE_PATH)
        return True
    except Exception:
        return False


def has_saved_progress(data=None):
    d = save_data if data is None else data
    return (
        len(d.get("completed_missions", [])) > 0
        or d.get("unlocked_missions", 1) > 1
        or d.get("career_score", 0) > 0
        or d.get("total_kills", 0) > 0
    )


save_data = load_save_data()
settings = save_data["settings"]


# =====================================================================
# DISPLAY & VIEWPORT SCALING MANAGER (Windowed / Borderless / Fullscreen)
# =====================================================================
window_surface = None
canvas = pygame.Surface((VIRTUAL_W, VIRTUAL_H))
viewport_rect = pygame.Rect(0, 0, VIRTUAL_W, VIRTUAL_H)


def apply_display_mode():
    global window_surface, viewport_rect
    mode = settings.get("display_mode", "windowed")
    res_idx = max(0, min(len(RESOLUTIONS) - 1, settings.get("res_index", 1)))
    rw, rh = RESOLUTIONS[res_idx]
    try:
        if mode == "fullscreen":
            window_surface = pygame.display.set_mode((rw, rh), pygame.FULLSCREEN)
        elif mode == "borderless":
            info_obj = pygame.display.Info()
            dw = info_obj.current_w if info_obj.current_w > 0 else rw
            dh = info_obj.current_h if info_obj.current_h > 0 else rh
            window_surface = pygame.display.set_mode((dw, dh), pygame.NOFRAME)
        else:
            window_surface = pygame.display.set_mode((rw, rh), pygame.RESIZABLE)
    except Exception:
        window_surface = pygame.display.set_mode((VIRTUAL_W, VIRTUAL_H))
    pygame.display.set_caption("AVENGERS: DOOMSDAY")
    recompute_viewport()


def recompute_viewport():
    global viewport_rect
    if window_surface is None:
        viewport_rect = pygame.Rect(0, 0, VIRTUAL_W, VIRTUAL_H)
        return
    ww, wh = window_surface.get_size()
    if ww <= 0 or wh <= 0:
        viewport_rect = pygame.Rect(0, 0, VIRTUAL_W, VIRTUAL_H)
        return
    scale = min(ww / VIRTUAL_W, wh / VIRTUAL_H)
    vw = int(VIRTUAL_W * scale)
    vh = int(VIRTUAL_H * scale)
    vx = (ww - vw) // 2
    vy = (wh - vh) // 2
    viewport_rect = pygame.Rect(vx, vy, vw, vh)


def screen_to_virtual(mx, my):
    if viewport_rect.width <= 0 or viewport_rect.height <= 0:
        return mx, my
    vx = (mx - viewport_rect.x) * (VIRTUAL_W / viewport_rect.width)
    vy = (my - viewport_rect.y) * (VIRTUAL_H / viewport_rect.height)
    return int(max(0, min(VIRTUAL_W - 1, vx))), int(max(0, min(VIRTUAL_H - 1, vy)))


def present_frame():
    if window_surface is None:
        return
    ww, wh = window_surface.get_size()
    if ww == VIRTUAL_W and wh == VIRTUAL_H and viewport_rect.x == 0 and viewport_rect.y == 0:
        window_surface.blit(canvas, (0, 0))
    else:
        window_surface.fill((2, 5, 7))
        scaled = pygame.transform.smoothscale(canvas, (viewport_rect.width, viewport_rect.height))
        window_surface.blit(scaled, viewport_rect.topleft)
    pygame.display.flip()


apply_display_mode()


# =====================================================================
# PROCEDURAL SYNTH AUDIO & BACKGROUND MUSIC ENGINE
# =====================================================================
def make_sound(freq_start, freq_end, duration, volume=0.18, wave="square"):
    if not pygame.mixer.get_init():
        return None
    sample_rate = 22050
    n_samples = max(1, int(sample_rate * duration))
    buf = array.array("h")
    phase = 0.0
    for i in range(n_samples):
        t = i / max(1, n_samples - 1)
        freq = freq_start + (freq_end - freq_start) * t
        phase += (2.0 * math.pi * freq) / sample_rate
        if wave == "square":
            val = 1.0 if math.sin(phase) >= 0 else -1.0
        elif wave == "saw":
            val = 2.0 * ((phase / math.tau) % 1.0) - 1.0
        elif wave == "noise":
            val = random.uniform(-1.0, 1.0)
        else:
            val = math.sin(phase)
        env = (1.0 - t) ** 1.45
        sample = int(max(-32767, min(32767, val * env * volume * 32767)))
        buf.append(sample)
    try:
        return pygame.mixer.Sound(buffer=buf)
    except Exception:
        return None


def make_synth_music_loop():
    if not pygame.mixer.get_init():
        return None
    sample_rate = 22050
    duration = 8.0
    n_samples = int(sample_rate * duration)
    buf = array.array("h")
    bass_notes = [73.42, 58.27, 49.00, 55.00]
    arp_notes = [293.66, 349.23, 440.00, 523.25, 440.00, 349.23, 329.63, 440.00]
    for i in range(n_samples):
        t = i / sample_rate
        bar = int(t // 2.0) % 4
        step = int(t * 4.0) % 8
        step_frac = (t * 4.0) % 1.0
        b_freq = bass_notes[bar]
        a_freq = arp_notes[step] * (1.0 if bar % 2 == 0 else 1.12246)
        bass = math.sin(math.tau * b_freq * t) * 0.45 + (1.0 if math.sin(math.tau * b_freq * t) >= 0 else -1.0) * 0.12
        arp_env = (1.0 - step_frac) ** 2.2
        arp = math.sin(math.tau * a_freq * t) * 0.28 * arp_env
        pad = math.sin(math.tau * (b_freq * 3.0) * t) * 0.10
        val = (bass + arp + pad) * 0.22
        buf.append(int(max(-32767, min(32767, val * 32767))))
    try:
        return pygame.mixer.Sound(buffer=buf)
    except Exception:
        return None


SFX_LASER = make_sound(920, 260, 0.09, 0.13, "square")
SFX_ARCANE = make_sound(660, 990, 0.11, 0.12, "sine")
SFX_THUNDER = make_sound(310, 95, 0.15, 0.16, "saw")
SFX_MISSILE = make_sound(360, 780, 0.18, 0.15, "saw")
SFX_EXPLODE = make_sound(185, 36, 0.32, 0.22, "noise")
SFX_STABILIZE = make_sound(440, 1040, 0.28, 0.19, "sine")
SFX_HIT = make_sound(165, 65, 0.17, 0.20, "noise")
SFX_PICKUP = make_sound(580, 1220, 0.15, 0.15, "sine")
SFX_ULT = make_sound(210, 1020, 0.48, 0.22, "saw")
SFX_CLICK = make_sound(740, 920, 0.06, 0.12, "sine")
SFX_ACHIEVE = make_sound(523, 1046, 0.34, 0.19, "sine")
BGM_LOOP = make_synth_music_loop()
music_channel = None


def apply_audio_volumes():
    global music_channel
    if not pygame.mixer.get_init():
        return
    muted = settings.get("muted", False)
    master = 0.0 if muted else settings.get("master_vol", 0.85)
    sfx_v = master * settings.get("sfx_vol", 0.80)
    mus_v = master * settings.get("music_vol", 0.45)
    for s in (SFX_LASER, SFX_ARCANE, SFX_THUNDER, SFX_MISSILE, SFX_EXPLODE,
              SFX_STABILIZE, SFX_HIT, SFX_PICKUP, SFX_ULT, SFX_CLICK, SFX_ACHIEVE):
        if s is not None:
            s.set_volume(max(0.0, min(1.0, sfx_v)))
    if BGM_LOOP is not None:
        BGM_LOOP.set_volume(max(0.0, min(1.0, mus_v)))
        if music_channel is None:
            music_channel = pygame.mixer.Channel(0)
        if not music_channel.get_busy():
            music_channel.play(BGM_LOOP, loops=-1)


def play_sfx(snd):
    if snd is not None and not settings.get("muted", False):
        try:
            snd.play()
        except Exception:
            pass


apply_audio_volumes()

# Deep Space Starfield & Nebula Atmosphere
random.seed(616)
stars = [
    (
        random.randrange(VIRTUAL_W),
        random.randrange(VIRTUAL_H),
        random.choice((1, 1, 2, 2)),
        random.uniform(0.015, 0.065),
        random.uniform(0, math.tau)
    )
    for _ in range(380)
]
haze = pygame.Surface((VIRTUAL_W, VIRTUAL_H), pygame.SRCALPHA)
pygame.draw.ellipse(haze, (18, 112, 72, 26), (120, 110, 680, 380))
pygame.draw.ellipse(haze, (175, 118, 28, 20), (540, 310, 620, 360))
pygame.draw.ellipse(haze, (35, 95, 155, 22), (340, 180, 560, 340))

# =====================================================================
# LEVEL-SPECIFIC PROCEDURAL SPACE ENVIRONMENTS (LEVELS 2, 3, 4, 5)
# =====================================================================
_bg_rng = random.Random(202605)

# Level 2: Asteroid Belt (multi-depth parallax rocky asteroids & cosmic dust)
asteroid_belt_items = []
for _ in range(44):
    layer = _bg_rng.choices([0, 1, 2], weights=[18, 16, 10])[0]  # 0=far, 1=mid, 2=near
    rad = _bg_rng.randint(7, 13) if layer == 0 else (_bg_rng.randint(15, 25) if layer == 1 else _bg_rng.randint(28, 44))
    verts = []
    n_v = _bg_rng.randint(7, 11)
    for k in range(n_v):
        ang = (k / n_v) * math.tau + _bg_rng.uniform(-0.18, 0.18)
        dist_r = rad * _bg_rng.uniform(0.72, 1.15)
        verts.append((math.cos(ang) * dist_r, math.sin(ang) * dist_r))
    tone = _bg_rng.choice([
        (68, 64, 60), (86, 78, 70), (56, 54, 58), (96, 84, 72), (74, 72, 76)
    ])
    shade_scale = 0.55 if layer == 0 else (0.78 if layer == 1 else 0.96)
    base_col = tuple(max(18, min(145, int(c * shade_scale))) for c in tone)
    hi_col = tuple(min(175, int(c + 24 * shade_scale)) for c in base_col)
    sh_col = tuple(max(10, int(c * 0.52)) for c in base_col)
    craters = []
    for _ in range(_bg_rng.randint(1, 3)):
        ca = _bg_rng.uniform(0, math.tau)
        cd = rad * _bg_rng.uniform(0.15, 0.48)
        cr = max(2, int(rad * _bg_rng.uniform(0.14, 0.26)))
        craters.append((math.cos(ca) * cd, math.sin(ca) * cd, cr))
    asteroid_belt_items.append({
        "x": _bg_rng.uniform(0, VIRTUAL_W),
        "y": _bg_rng.uniform(0, VIRTUAL_H),
        "vx": _bg_rng.uniform(-16.0, -4.0) * (0.45 + layer * 0.45),
        "vy": _bg_rng.uniform(-4.5, 4.5) * (0.45 + layer * 0.45),
        "par": 0.025 + layer * 0.032,
        "rot": _bg_rng.uniform(0, math.tau),
        "rot_spd": _bg_rng.uniform(-0.35, 0.35) * (1.1 - layer * 0.2),
        "verts": verts,
        "base_col": base_col,
        "hi_col": hi_col,
        "sh_col": sh_col,
        "craters": craters,
        "layer": layer,
    })

asteroid_dust_haze = pygame.Surface((VIRTUAL_W, VIRTUAL_H), pygame.SRCALPHA)
pygame.draw.ellipse(asteroid_dust_haze, (78, 68, 58, 22), (-80, 120, 920, 340))
pygame.draw.ellipse(asteroid_dust_haze, (54, 58, 68, 24), (480, 260, 960, 380))
pygame.draw.ellipse(asteroid_dust_haze, (92, 76, 60, 16), (260, 40, 820, 290))

# Level 3: Orion Nebula (layered purple, blue, pink, crimson clouds + glowing stars)
orion_base_haze = pygame.Surface((VIRTUAL_W, VIRTUAL_H), pygame.SRCALPHA)
_orion_clouds = [
    ((68, 26, 128, 38), (60, 60, 760, 440)),
    ((148, 38, 112, 30), (420, 90, 820, 460)),
    ((34, 78, 168, 34), (180, 250, 880, 440)),
    ((186, 56, 94, 24), (560, 210, 640, 360)),
    ((112, 44, 172, 28), (110, 340, 680, 360)),
    ((46, 122, 198, 22), (760, 70, 560, 340)),
]
for col_rgba, rect_t in _orion_clouds:
    pygame.draw.ellipse(orion_base_haze, col_rgba, rect_t)

orion_wisps = []
for _ in range(12):
    w_w = _bg_rng.randint(240, 440)
    w_h = _bg_rng.randint(140, 260)
    surf = pygame.Surface((w_w, w_h), pygame.SRCALPHA)
    w_col = _bg_rng.choice([
        (165, 52, 132, 20),
        (88, 44, 178, 22),
        (48, 118, 205, 20),
        (205, 76, 118, 17),
    ])
    pygame.draw.ellipse(surf, w_col, (0, 0, w_w, w_h))
    pygame.draw.ellipse(surf, (w_col[0], w_col[1], w_col[2], max(8, w_col[3] - 6)),
                        (w_w // 6, w_h // 6, w_w * 2 // 3, w_h * 2 // 3))
    orion_wisps.append({
        "surf": surf,
        "x": _bg_rng.uniform(0, VIRTUAL_W),
        "y": _bg_rng.uniform(0, VIRTUAL_H),
        "par": _bg_rng.uniform(0.02, 0.055),
        "phase": _bg_rng.uniform(0, math.tau),
        "amp_x": _bg_rng.uniform(12.0, 28.0),
        "amp_y": _bg_rng.uniform(8.0, 18.0),
        "spd": _bg_rng.uniform(0.25, 0.55),
    })

orion_glow_stars = [
    (
        _bg_rng.randint(60, VIRTUAL_W - 60),
        _bg_rng.randint(70, VIRTUAL_H - 40),
        _bg_rng.choice([(175, 225, 255), (255, 195, 235), (215, 185, 255), (255, 232, 205)]),
        _bg_rng.uniform(0.02, 0.05),
        _bg_rng.uniform(0, math.tau),
        _bg_rng.randint(2, 4),
    )
    for _ in range(36)
]

# Level 4: Black Hole Region (accretion disk, gravitational lensing halo, infall particles)
bh_particles = [
    {
        "ang": _bg_rng.uniform(0, math.tau),
        "rad": _bg_rng.uniform(95, 340),
        "spd": _bg_rng.uniform(0.18, 0.65),
        "col": _bg_rng.choice([(255, 178, 72), (255, 124, 48), (168, 210, 255), (255, 225, 155)]),
        "size": _bg_rng.choice([1, 1, 2]),
    }
    for _ in range(130)
]

# Level 5: Andromeda Galaxy (tilted spiral galaxy surface with bright core & spiral dust arms)
def _build_andromeda_surface():
    gw, gh = 1040, 560
    surf = pygame.Surface((gw, gh), pygame.SRCALPHA)
    gcx, gcy = gw // 2, gh // 2

    # Outer galactic halo
    pygame.draw.ellipse(surf, (42, 62, 138, 24), (40, 40, gw - 80, gh - 80))
    pygame.draw.ellipse(surf, (78, 54, 156, 26), (140, 85, gw - 280, gh - 170))
    pygame.draw.ellipse(surf, (64, 108, 196, 26), (220, 120, gw - 440, gh - 240))

    # Detailed logarithmic spiral arms & cosmic dust lanes
    rng_a = random.Random(50505)
    for arm in range(2):
        arm_offset = arm * math.pi
        for step in range(340):
            t = step / 340.0
            theta = arm_offset + t * 3.85 * math.pi
            r_base = 24.0 + t * 445.0
            for _ in range(3):
                spread = rng_a.gauss(0.0, 14.0 + t * 28.0)
                ang_j = theta + rng_a.uniform(-0.14, 0.14)
                px = gcx + math.cos(ang_j) * (r_base + spread)
                py = gcy + math.sin(ang_j) * (r_base * 0.44 + spread * 0.44)
                if 8 <= px < gw - 8 and 8 <= py < gh - 8:
                    alpha = max(10, int((1.0 - t * 0.72) * 38))
                    c_choice = rng_a.choice([
                        (115, 168, 255, alpha),
                        (165, 135, 255, alpha),
                        (215, 228, 255, alpha),
                        (86, 132, 228, alpha),
                    ])
                    rad_blob = rng_a.randint(4, 13)
                    pygame.draw.circle(surf, c_choice, (int(px), int(py)), rad_blob)
                    if rng_a.random() < 0.35:
                        pygame.draw.circle(surf, (235, 244, 255, min(190, alpha * 3)), (int(px), int(py)), 1)

    # Dark cosmic dust lane along inner disk
    for step in range(180):
        t = step / 180.0
        theta = 0.45 + t * 3.1 * math.pi
        r_base = 42.0 + t * 310.0
        px = gcx + math.cos(theta) * r_base
        py = gcy + math.sin(theta) * (r_base * 0.44)
        pygame.draw.circle(surf, (10, 12, 26, 30), (int(px), int(py)), 9)

    # Bright galactic core & bulge
    for r_x, r_y, col in [
        (210, 108, (132, 152, 245, 34)),
        (145, 76, (186, 198, 255, 48)),
        (92, 48, (226, 232, 255, 68)),
        (52, 28, (248, 248, 255, 95)),
    ]:
        pygame.draw.ellipse(surf, col, (gcx - r_x, gcy - r_y, r_x * 2, r_y * 2))

    return pygame.transform.rotozoom(surf, -22.0, 1.0)


andromeda_galaxy_surf = _build_andromeda_surface()
andromeda_star_clusters = [
    (
        _bg_rng.randint(40, VIRTUAL_W - 40),
        _bg_rng.randint(60, VIRTUAL_H - 30),
        _bg_rng.choice([(175, 205, 255), (225, 215, 255), (255, 250, 255), (145, 180, 255)]),
        _bg_rng.uniform(0.015, 0.055),
        _bg_rng.uniform(0, math.tau),
        _bg_rng.choice([1, 2, 2]),
    )
    for _ in range(95)
]


def draw_level_background(dt, active_gameplay, shake_ox, shake_oy):
    # Level 1 (mission_i == 0): Preserve original background 100% unchanged
    if mission_i == 0:
        canvas.fill(BG)
        for x, y, r, par, phase in stars:
            sx = int((x - ship.x * par) % VIRTUAL_W)
            sy = int((y - ship.y * par) % VIRTUAL_H)
            twinkle = 115 + int(45 * math.sin(sim_time * 3.0 + phase))
            pygame.draw.circle(canvas, (twinkle - 20, twinkle + 15, twinkle + 5), (sx, sy), r)
        return

    # Level 2 (mission_i == 1): Asteroid Belt
    if mission_i == 1:
        canvas.fill((7, 7, 10))
        canvas.blit(asteroid_dust_haze, (int((-ship.x * 0.015) % 80 - 40 + shake_ox), int((-ship.y * 0.015) % 60 - 30 + shake_oy)))
        for x, y, r, par, phase in stars:
            sx = int((x - ship.x * par) % VIRTUAL_W)
            sy = int((y - ship.y * par) % VIRTUAL_H)
            twinkle = 108 + int(38 * math.sin(sim_time * 2.6 + phase))
            pygame.draw.circle(canvas, (twinkle + 8, twinkle + 4, twinkle - 6), (sx, sy), r)

        for ast in asteroid_belt_items:
            if active_gameplay:
                ast["x"] = (ast["x"] + ast["vx"] * dt) % (VIRTUAL_W + 120)
                ast["y"] = (ast["y"] + ast["vy"] * dt) % (VIRTUAL_H + 120)
                ast["rot"] = (ast["rot"] + ast["rot_spd"] * dt) % math.tau
            ax = ((ast["x"] - ship.x * ast["par"]) % (VIRTUAL_W + 120)) - 60 + shake_ox
            ay = ((ast["y"] - ship.y * ast["par"]) % (VIRTUAL_H + 120)) - 60 + shake_oy
            cos_r = math.cos(ast["rot"])
            sin_r = math.sin(ast["rot"])
            poly = [
                (int(ax + vx * cos_r - vy * sin_r), int(ay + vx * sin_r + vy * cos_r))
                for vx, vy in ast["verts"]
            ]
            pygame.draw.polygon(canvas, ast["base_col"], poly)
            pygame.draw.polygon(canvas, ast["hi_col"], poly, 1)
            for cx_off, cy_off, cr in ast["craters"]:
                ccx = int(ax + cx_off * cos_r - cy_off * sin_r)
                ccy = int(ay + cx_off * sin_r + cy_off * cos_r)
                pygame.draw.circle(canvas, ast["sh_col"], (ccx, ccy), cr)
        return

    # Level 3 (mission_i == 2): Orion Nebula
    if mission_i == 2:
        canvas.fill((8, 5, 18))
        canvas.blit(orion_base_haze, (shake_ox, shake_oy))
        for wisp in orion_wisps:
            wx = int((wisp["x"] - ship.x * wisp["par"] + math.cos(sim_time * wisp["spd"] + wisp["phase"]) * wisp["amp_x"]) % (VIRTUAL_W + 240)) - 120 + shake_ox
            wy = int((wisp["y"] - ship.y * wisp["par"] + math.sin(sim_time * wisp["spd"] + wisp["phase"]) * wisp["amp_y"]) % (VIRTUAL_H + 180)) - 90 + shake_oy
            canvas.blit(wisp["surf"], (wx, wy))
        for x, y, r, par, phase in stars:
            sx = int((x - ship.x * par) % VIRTUAL_W)
            sy = int((y - ship.y * par) % VIRTUAL_H)
            twinkle = 120 + int(48 * math.sin(sim_time * 3.2 + phase))
            pygame.draw.circle(canvas, (min(255, twinkle + 25), max(40, twinkle - 10), min(255, twinkle + 45)), (sx, sy), r)
        for gx, gy, gcol, gpar, gphase, gr in orion_glow_stars:
            sx = int((gx - ship.x * gpar) % VIRTUAL_W) + shake_ox
            sy = int((gy - ship.y * gpar) % VIRTUAL_H) + shake_oy
            pulse_s = 0.75 + 0.25 * math.sin(sim_time * 2.8 + gphase)
            halo_r = max(4, int((gr + 4) * pulse_s))
            pygame.draw.circle(canvas, (gcol[0] // 3, gcol[1] // 3, gcol[2] // 3), (sx, sy), halo_r)
            pygame.draw.circle(canvas, gcol, (sx, sy), max(1, gr - 1))
        return

    # Level 4 (mission_i == 3): Black Hole Region
    if mission_i == 3:
        canvas.fill((3, 4, 9))
        bh_x = int(singularity.x - (ship.x - singularity.x) * 0.025 + shake_ox)
        bh_y = int(singularity.y - (ship.y - singularity.y) * 0.025 + shake_oy)

        # Distant stars bent subtly toward the black hole's gravitational well
        for x, y, r, par, phase in stars:
            sx = (x - ship.x * par) % VIRTUAL_W
            sy = (y - ship.y * par) % VIRTUAL_H
            dx = sx - bh_x
            dy = sy - bh_y
            dist = math.hypot(dx, dy)
            if 65 < dist < 320:
                pull = (1.0 - dist / 320.0) * 18.0
                sx -= (dx / dist) * pull
                sy -= (dy / dist) * pull
            twinkle = 110 + int(42 * math.sin(sim_time * 2.9 + phase))
            pygame.draw.circle(canvas, (twinkle - 10, twinkle, min(255, twinkle + 32)), (int(sx), int(sy)), r)

        # Gravitational lensing outer rings & warm/amber accretion disk
        for lr, lcol in [(270, (24, 34, 62)), (225, (42, 46, 78)), (185, (72, 54, 42))]:
            pygame.draw.circle(canvas, lcol, (bh_x, bh_y), lr, 1)

        # Back half of tilted accretion disk
        for rx, ry, col, w in [
            (255, 76, (118, 48, 22), 5),
            (215, 62, (186, 86, 30), 4),
            (175, 49, (238, 146, 52), 3),
            (142, 39, (255, 212, 118), 2),
        ]:
            pygame.draw.arc(canvas, col, (bh_x - rx, bh_y - ry, rx * 2, ry * 2), 0.0, math.pi, w)

        # Gravitational lensing top & bottom Einstein arcs
        pygame.draw.arc(canvas, (215, 132, 54), (bh_x - 118, bh_y - 118, 236, 236), 0.15, math.pi - 0.15, 3)
        pygame.draw.arc(canvas, (150, 92, 42), (bh_x - 114, bh_y - 114, 228, 228), math.pi + 0.2, math.tau - 0.2, 2)

        # Orbiting accretion particles spiraling inward
        for bp in bh_particles:
            if active_gameplay:
                bp["ang"] = (bp["ang"] + bp["spd"] * dt) % math.tau
                bp["rad"] -= 6.5 * dt
                if bp["rad"] < 88:
                    bp["rad"] = 335.0
            px = int(bh_x + math.cos(bp["ang"]) * bp["rad"])
            py = int(bh_y + math.sin(bp["ang"]) * bp["rad"] * 0.34)
            pygame.draw.circle(canvas, bp["col"], (px, py), bp["size"])

        # Event horizon shadow & photon ring
        pygame.draw.circle(canvas, (2, 2, 5), (bh_x, bh_y), 86)
        pygame.draw.circle(canvas, (255, 174, 76), (bh_x, bh_y), 88, 2)
        pygame.draw.circle(canvas, (125, 175, 255), (bh_x, bh_y), 93, 1)

        # Front half of tilted accretion disk
        for rx, ry, col, w in [
            (255, 76, (128, 54, 24), 5),
            (215, 62, (198, 96, 34), 4),
            (175, 49, (246, 158, 58), 3),
            (142, 39, (255, 222, 134), 2),
        ]:
            pygame.draw.arc(canvas, col, (bh_x - rx, bh_y - ry, rx * 2, ry * 2), math.pi, math.tau, w)
        return

    # Level 5 (mission_i >= 4): Andromeda Galaxy
    canvas.fill((4, 5, 14))
    for x, y, r, par, phase in stars:
        sx = int((x - ship.x * par) % VIRTUAL_W)
        sy = int((y - ship.y * par) % VIRTUAL_H)
        twinkle = 115 + int(44 * math.sin(sim_time * 3.0 + phase))
        pygame.draw.circle(canvas, (min(255, twinkle + 10), min(255, twinkle + 15), min(255, twinkle + 46)), (sx, sy), r)

    gx = int(singularity.x - (ship.x - singularity.x) * 0.03 + math.cos(sim_time * 0.16) * 14 + shake_ox)
    gy = int(singularity.y - (ship.y - singularity.y) * 0.03 + math.sin(sim_time * 0.14) * 10 + shake_oy)
    g_rect = andromeda_galaxy_surf.get_rect(center=(gx, gy))
    canvas.blit(andromeda_galaxy_surf, g_rect.topleft)

    for cx_s, cy_s, ccol, cpar, cphase, cr in andromeda_star_clusters:
        sx = int((cx_s - ship.x * cpar) % VIRTUAL_W) + shake_ox
        sy = int((cy_s - ship.y * cpar) % VIRTUAL_H) + shake_oy
        tw = 0.72 + 0.28 * math.sin(sim_time * 2.5 + cphase)
        col_t = tuple(max(30, min(255, int(v * tw))) for v in ccol)
        pygame.draw.circle(canvas, col_t, (sx, sy), cr)


def draw_playfield_haze(shake_ox, shake_oy):
    # Level 1: Keep original haze untouched
    if mission_i == 0:
        canvas.blit(haze, (shake_ox, shake_oy))
    elif mission_i == 2:
        # Subtle inner nebula glow inside playfield for Level 3
        canvas.blit(orion_base_haze, (shake_ox, shake_oy))


# =====================================================================
# RUNTIME STATE & GAMEPLAY VARIABLES
# =====================================================================
MAX_PARTICLES = 260
MAX_FLOATING_TEXTS = 18

angles = [random.random() * math.tau for _ in planets]
secured_worlds = [False] * len(planets)
world_charge = [0.0] * len(planets)

selected = 0
planet_drawer_open = False
ship_class_idx = save_data.get("selected_ship", 0) % len(SHIP_CLASSES)
game_state = "INSTRUCTIONS"  # "INSTRUCTIONS", "MENU", "MISSION_SELECT", "PLAYING", "MISSION_COMPLETE", "DESTROYED", "VICTORY"
overlay_screen = None  # None, "HANGAR", "SETTINGS", "ACHIEVEMENTS", "CREDITS", "PAUSE", "CONFIRM_QUIT", "CONFIRM_MENU", "CONFIRM_RESTART", "CONFIRM_NEW_GAME"
prev_overlay = None
settings_tab = "DISPLAY"
rebinding_action = None

campaign_intro_timer = 0.0

speed = 1.0
zoom = 1.0
sim_time = 0.0
shake_timer = 0.0
hitstop_timer = 0.0

# Player Ship State
ship = pygame.Vector2(singularity.x - 360, singularity.y - 210)
velocity = pygame.Vector2(0, 0)
heading = 0.0
hull = 100.0
max_hull = 100.0
shield_hp = 0.0
fire_cd = 0.0
missile_cd = 0.0
ult_cd = 0.0
invuln_timer = 0.0
shot_counter = 0

# Mouse-controlled on-screen flight joystick (Dynamic Click-and-Hold)
joystick_active = False
joystick_origin = pygame.Vector2(area.right - 108, area.bottom - 108)
joystick_vector = pygame.Vector2(0, 0)
JOYSTICK_RADIUS = 72


def joystick_center():
    return pygame.Vector2(joystick_origin)


def activate_mouse_joystick(mouse_virtual_pos):
    global joystick_active, joystick_origin, joystick_vector
    joystick_active = True
    joystick_origin = pygame.Vector2(mouse_virtual_pos)
    joystick_vector = pygame.Vector2(0, 0)


def deactivate_mouse_joystick():
    global joystick_active, joystick_vector
    joystick_active = False
    joystick_vector = pygame.Vector2(0, 0)


def update_mouse_joystick(mouse_virtual_pos):
    global joystick_vector
    offset = pygame.Vector2(mouse_virtual_pos) - joystick_origin
    if offset.length() > JOYSTICK_RADIUS:
        offset.scale_to_length(JOYSTICK_RADIUS)
    joystick_vector = offset / JOYSTICK_RADIUS


def draw_mouse_joystick():
    if not joystick_active:
        return
    center = joystick_center()
    knob = center + joystick_vector * JOYSTICK_RADIUS
    pygame.draw.circle(canvas, (10, 24, 31), (int(center.x), int(center.y)), JOYSTICK_RADIUS + 8)
    pygame.draw.circle(canvas, DOOM_GREEN, (int(center.x), int(center.y)), JOYSTICK_RADIUS, 3)
    pygame.draw.circle(canvas, (35, 75, 87), (int(center.x), int(center.y)), 40, 1)
    pygame.draw.circle(canvas, (20, 55, 67), (int(knob.x), int(knob.y)), 27)
    pygame.draw.circle(canvas, ARC_BLUE, (int(knob.x), int(knob.y)), 27, 3)

# Active Buff Timers
overdrive_timer = 0.0
magnet_timer = 0.0
quantum_speed_timer = 0.0
time_freeze_timer = 0.0
double_reward_timer = 0.0

# Mission & Combat Stats
score = 0
shards = save_data.get("shards", 50)
level_found = 0
total_found = 0
mission_kills = 0
mission_green_kills = 0
mission_red_kills = 0
mission_damage_taken = 0.0
mission_elapsed = 0.0
event_timer = 18.0
last_mission_summary = None

# Hangar feedback banner
hangar_feedback = ""
hangar_feedback_color = DOOM_GREEN
hangar_feedback_timer = 0.0

combo = 1
combo_timer = 0.0
combo_announce = ""
combo_announce_timer = 0.0
mission_i = 0

upgrades = {
    "repulsor": {"name": "Repulsor Overclock",   "desc": "+1 Barrel & +25% Plasma Damage",          "level": save_data["upgrades"]["repulsor"], "max": 5, "base_cost": 40},
    "missile":  {"name": "Arc-Missile Salvo",    "desc": "+1 Homing Missile & Higher Blast Damage",   "level": save_data["upgrades"]["missile"],  "max": 5, "base_cost": 45},
    "hull":     {"name": "Vibranium Nano-Armor", "desc": "+25 Max Health & Full Emergency Repair",    "level": save_data["upgrades"]["hull"],     "max": 5, "base_cost": 35},
    "tether":   {"name": "Core Thruster Drive",  "desc": "+18% Flight Speed, Agility & Tether",      "level": save_data["upgrades"]["tether"],   "max": 5, "base_cost": 40},
}


def upgrade_cost(key):
    u = upgrades[key]
    return int(round(u["base_cost"] * (1.42 ** (u["level"] - 1))))


# Dynamic Lists
objects = []
hidden_caches = []
lasers = []
missiles = []
enemy_bolts = []
enemies = []
particles = []
shockwaves = []
floating_texts = []
pickups = []
boss = None
enemy_spawn_timer = 1.5

# Achievement Popup Queue
achievement_popups = []

beacon_names = [
    "Latveria Rift",
    "Quantum Beacon",
    "Sanctum Seal",
    "Kang Core",
    "Time-Anchor",
    "Vibranium Cache",
    "Doombot Relay",
    "Void Nexus"
]
beacon_colors = [DOOM_GREEN, STARK_GOLD, ARC_BLUE, STARK_RED]


# =====================================================================
# ACHIEVEMENT & PROGRESSION HELPERS
# =====================================================================
def unlock_achievement(ach_id):
    if ach_id in save_data["achievements"]:
        return
    ach = next((a for a in ACHIEVEMENTS_DEF if a["id"] == ach_id), None)
    if ach is None:
        return
    save_data["achievements"].append(ach_id)
    achievement_popups.append({
        "title": ach["title"],
        "desc": ach["desc"],
        "timer": 3.8
    })
    play_sfx(SFX_ACHIEVE)
    write_save_data(save_data)


def check_progression_unlocks():
    if save_data["total_kills"] >= 1:
        unlock_achievement("first_blood")
    if save_data["total_kills"] >= 25:
        unlock_achievement("slayer_25")
    if save_data["total_kills"] >= 100:
        unlock_achievement("slayer_100")
    if save_data["highest_combo"] >= 8:
        unlock_achievement("combo_8")
    if save_data["highest_combo"] >= 12:
        unlock_achievement("combo_12")
    if save_data["caches_found"] >= 5:
        unlock_achievement("cache_hunter")
    if any(u["level"] >= 5 for u in upgrades.values()):
        unlock_achievement("max_upgrade")
    if ("omega_prime" not in save_data["unlocked_ships"] and
            (len(save_data["completed_missions"]) >= len(missions) or save_data["career_score"] >= 6000)):
        save_data["unlocked_ships"].append("omega_prime")
        achievement_popups.append({
            "title": "NEW SHIP UNLOCKED!",
            "desc": "Iron-Sorcerer Mk-Omega available in Hangar!",
            "timer": 4.2
        })
        play_sfx(SFX_ACHIEVE)
    if len(save_data["unlocked_ships"]) >= len(SHIP_CLASSES):
        unlock_achievement("fleet_cmd")


# =====================================================================
# VISUAL EFFECTS & FLOATING TEXT
# =====================================================================
def add_floating_text(pos, msg, color=STARK_GOLD):
    if len(floating_texts) >= MAX_FLOATING_TEXTS:
        floating_texts.pop(0)
    floating_texts.append({
        "pos": pygame.Vector2(pos),
        "msg": msg,
        "color": color,
        "life": 1.25,
        "max_life": 1.25
    })


def add_shockwave(pos, color=DOOM_GREEN, max_r=65):
    if len(shockwaves) >= 24:
        shockwaves.pop(0)
    shockwaves.append({
        "pos": pygame.Vector2(pos),
        "r": 6.0,
        "max_r": max_r,
        "color": color,
        "life": 0.42,
        "max_life": 0.42
    })


def spawn_explosion(pos, colors=(STARK_GOLD, STARK_RED, DOOM_GREEN), count=18, speed_scale=1.0):
    if not settings.get("particles", True):
        return
    avail = MAX_PARTICLES - len(particles)
    if avail <= 0:
        return
    actual = min(count, avail)
    for _ in range(actual):
        ang = random.uniform(0, math.tau)
        spd = random.uniform(45, 210) * speed_scale
        particles.append({
            "pos": pygame.Vector2(pos),
            "vel": pygame.Vector2(math.cos(ang) * spd, math.sin(ang) * spd),
            "color": random.choice(colors),
            "life": random.uniform(0.26, 0.58),
            "max_life": 0.58,
            "size": random.uniform(2.0, 4.2)
        })


def trigger_shake(dur):
    global shake_timer
    if settings.get("screen_shake", True):
        shake_timer = max(shake_timer, dur)


def increment_combo(amount=1, reason=None):
    global combo, combo_timer, combo_announce, combo_announce_timer
    old = combo
    combo = min(12, combo + amount)
    combo_timer = 5.0
    if combo > save_data["highest_combo"]:
        save_data["highest_combo"] = combo
    check_progression_unlocks()
    milestones = {3: "3x COMBO!", 5: "5x DOMINATING!", 8: "8x UNSTOPPABLE!", 12: "12x MULTIVERSE LEGEND!"}
    for m_val, m_txt in milestones.items():
        if old < m_val <= combo:
            combo_announce = m_txt
            combo_announce_timer = 1.8
            play_sfx(SFX_STABILIZE)
            break
    if reason:
        add_floating_text(ship + pygame.Vector2(0, -18), reason, ARC_BLUE)


# =====================================================================
# COMBAT, ENEMIES, BOSS & MISSION SETUP
# =====================================================================
def get_diff():
    idx = max(0, min(len(DIFFICULTIES) - 1, settings.get("difficulty_idx", 1)))
    return DIFFICULTIES[idx]


def recompute_player_hull(heal_full=False):
    global max_hull, hull
    sc = SHIP_CLASSES[ship_class_idx]
    old_max = max_hull
    max_hull = round(100.0 * sc["hull_mult"] + (upgrades["hull"]["level"] - 1) * 25.0)
    if heal_full or old_max <= 0:
        hull = float(max_hull)
    else:
        ratio = hull / max(1.0, old_max)
        hull = min(float(max_hull), max(1.0, round(max_hull * ratio)))


def damage_rocket(amount, label=None):
    global hull, shield_hp, invuln_timer, game_state, combo, mission_damage_taken
    if invuln_timer > 0 or game_state != "PLAYING":
        return
    diff = get_diff()
    actual = amount * diff["enemy_dmg"]
    if SHIP_CLASSES[ship_class_idx]["key"] == "thor" and label and "COLLISION" in label:
        actual *= 0.5

    if shield_hp > 0:
        absorbed = min(shield_hp, actual)
        shield_hp -= absorbed
        actual -= absorbed
        add_shockwave(ship, ARC_BLUE, 46)
        if actual <= 0:
            invuln_timer = 0.45
            add_floating_text(ship, "AEGIS SHIELD ABSORBED!", ARC_BLUE)
            play_sfx(SFX_PICKUP)
            return

    hull = max(0.0, hull - actual)
    mission_damage_taken += actual
    invuln_timer = 0.85
    trigger_shake(0.24)
    if combo > 1:
        combo = max(1, combo // 2)
    spawn_explosion(ship, (STARK_RED, STARK_GOLD), 15, 0.9)
    if label:
        add_floating_text(ship, f"-{int(round(actual))} {label}", STARK_RED)
    play_sfx(SFX_HIT)

    if hull <= 0:
        hull = 0.0
        deactivate_mouse_joystick()
        game_state = "DESTROYED"
        trigger_shake(0.70)
        spawn_explosion(ship, (STARK_RED, STARK_GOLD, DOOM_GREEN, WHITE), 70, 1.8)
        add_shockwave(ship, STARK_RED, 200)
        add_shockwave(ship, STARK_GOLD, 140)
        play_sfx(SFX_EXPLODE)
        play_sfx(SFX_ULT)
        sync_save_progress()


def choose_needed_enemy_color_and_type():
    m = missions[mission_i]
    green_needed = max(0, m.get("green_target", 0) - mission_green_kills)
    red_needed = max(0, m.get("red_target", 0) - mission_red_kills)

    active_green = sum(1 for e in enemies if e.get("color_tag") == "green")
    active_red = sum(1 for e in enemies if e.get("color_tag") == "red")

    rem_green = max(0, green_needed - active_green)
    rem_red = max(0, red_needed - active_red)

    if m.get("red_target", 0) <= 0:
        color_tag = "green"
    elif rem_red > 0 and rem_green <= 0:
        color_tag = "red"
    elif rem_green > 0 and rem_red <= 0:
        color_tag = "green"
    elif rem_red > 0 and rem_green > 0:
        # Bias toward whichever needed pool is proportionally larger
        color_tag = "red" if random.random() < (rem_red / (rem_red + rem_green)) else "green"
    else:
        # Both quotas are already met (e.g., boss phase) — spawn a balanced mix
        color_tag = "red" if (m.get("red_target", 0) > 0 and random.random() < 0.35) else "green"

    if color_tag == "red":
        etype = "red_cruiser" if (mission_i >= 2 and random.random() < 0.35) else "saboteur"
    else:
        if mission_i >= 1 and random.random() < 0.22 + mission_i * 0.04:
            etype = "cruiser"
        else:
            etype = "scout"
    return color_tag, etype


def spawn_enemy(force_type=None, force_color=None):
    diff = get_diff()
    ang = random.uniform(0, math.tau)
    dist = random.uniform(260, 380)
    ex = max(area.left + 36, min(area.right - 36, singularity.x + math.cos(ang) * dist * 1.45))
    ey = max(area.top + 36, min(area.bottom - 36, singularity.y + math.sin(ang) * dist))
    if pygame.Vector2(ex, ey).distance_to(ship) < 170:
        ex = area.right - 50 if ship.x < area.centerx else area.left + 50

    if force_type and force_color:
        color_tag, etype = force_color, force_type
    elif force_type == "elite":
        m = missions[mission_i]
        red_needed = max(0, m.get("red_target", 0) - mission_red_kills)
        color_tag = "red" if red_needed > 0 else "green"
        etype = "elite"
    else:
        color_tag, etype = choose_needed_enemy_color_and_type()

    base_hp = {
        "scout": 2.4,
        "cruiser": 4.2,
        "saboteur": 3.2,
        "red_cruiser": 5.0,
        "elite": 11.0,
    }.get(etype, 2.5)
    # Slight, gradual durability increase per level
    hp = round((base_hp + mission_i * 0.45) * diff["enemy_hp"], 1)

    enemies.append({
        "type": etype,
        "color_tag": color_tag,  # Authoritative enemy color: "green" or "red"
        "pos": pygame.Vector2(ex, ey),
        "vel": pygame.Vector2(0, 0),
        "angle": random.uniform(0, 360),
        "hp": hp,
        "max_hp": hp,
        "fire_cd": random.uniform(1.2, 2.4),
        "wobble": random.uniform(0, math.tau),
        "hit_flash": 0.0,
        "elite": (etype == "elite")
    })


def spawn_doom_boss():
    global boss
    if boss is not None:
        return
    m = missions[mission_i]
    diff = get_diff()
    hp = round(m.get("boss_hp", 140 + mission_i * 35) * diff["enemy_hp"])
    boss = {
        "name": m.get("boss_name", "DOCTOR DOOM CITADEL DREADNOUGHT"),
        "pos": pygame.Vector2(singularity.x, area.top + 105),
        "hp": hp,
        "max_hp": hp,
        "phase": 0.0,
        "beam_angle": 0.0,
        "fire_cd": 1.6,
        "hit_flash": 0.0,
        "shielded": (m.get("mode") == "endgame"),
    }
    trigger_shake(0.40)
    add_floating_text(ship, f"{boss['name']} ARRIVED!", STARK_RED)
    play_sfx(SFX_ULT)


def apply_reality_perk(planet_name):
    global hull, shield_hp, overdrive_timer, shards, score, quantum_speed_timer
    if planet_name == "Earth-616":
        hull = min(max_hull, hull + 25.0)
        shield_hp = min(50.0, shield_hp + 25.0)
        add_floating_text(ship, "+25 HEALTH & AEGIS SHIELD", ARC_BLUE)
    elif planet_name == "Latveria-Prime":
        shards += 40
        add_floating_text(ship, "+40 VIBRANIUM SHARDS", STARK_GOLD)
    elif planet_name == "Earth-828":
        overdrive_timer = max(overdrive_timer, 8.0)
        add_floating_text(ship, "8s RAPID REPULSOR SURGE", ARC_BLUE)
    elif planet_name == "Earth-10005":
        hull = min(max_hull, hull + 15.0)
        score += 300 * combo
        add_floating_text(ship, "+15 HEALTH & +300 SCORE", DOOM_GREEN)
    elif planet_name == "The Void":
        for hc in hidden_caches:
            hc["revealed"] = True
        add_floating_text(ship, "VOID CACHES REVEALED", VOID_PURPLE)
    elif planet_name == "Earth-928":
        increment_combo(2, "+2x COMBO SURGE")
    elif planet_name == "Quantum Realm":
        quantum_speed_timer = max(quantum_speed_timer, 8.0)
        add_floating_text(ship, "8s QUANTUM THRUSTER SPEED", ARC_BLUE)
    elif planet_name == "Battleworld":
        for en in enemies[:]:
            en["hp"] -= 35
            spawn_explosion(en["pos"], (DOOM_GREEN, STARK_GOLD), 14, 0.9)
            if en["hp"] <= 0:
                handle_enemy_destroyed(en)
        if boss is not None and not boss.get("shielded"):
            boss["hp"] -= 35
            boss["hit_flash"] = 0.25
        add_floating_text(ship, "35 ARCANE SURGE DAMAGE", STARK_RED)


def start_new_game_campaign():
    global save_data, settings, shards, ship_class_idx, score, total_found, combo, combo_timer
    preserved_settings = json.loads(json.dumps(settings))
    save_data = default_save_data()
    save_data["settings"] = preserved_settings
    settings = save_data["settings"]

    shards = save_data["shards"]
    ship_class_idx = 0
    score = 0
    total_found = 0
    combo = 1
    combo_timer = 0.0
    for k, u in upgrades.items():
        u["level"] = save_data["upgrades"][k]

    write_save_data(save_data)
    start_mission(0, full_reset_run=True, show_intro=False)


def continue_saved_campaign():
    global save_data, settings, shards, ship_class_idx
    save_data = load_save_data()
    settings = save_data["settings"]
    shards = save_data.get("shards", 50)
    ship_class_idx = save_data.get("selected_ship", 0) % len(SHIP_CLASSES)
    for k, u in upgrades.items():
        u["level"] = save_data["upgrades"].get(k, 1)
    apply_display_mode()
    apply_audio_volumes()
    target_m = min(len(missions) - 1, max(0, save_data.get("unlocked_missions", 1) - 1))
    start_mission(target_m, full_reset_run=False, show_intro=False)


def start_mission(idx, full_reset_run=False, show_intro=False):
    global mission_i, game_state, overlay_screen, level_found, invuln_timer, enemy_spawn_timer
    global hull, max_hull, shield_hp, boss, mission_kills, mission_green_kills, mission_red_kills
    global planet_drawer_open, mission_damage_taken, mission_elapsed, event_timer
    global overdrive_timer, magnet_timer, quantum_speed_timer, time_freeze_timer, double_reward_timer
    global score, total_found, combo, combo_timer, shards, heading, campaign_intro_timer

    mission_i = max(0, min(len(missions) - 1, idx))
    m = missions[mission_i]
    sc = SHIP_CLASSES[ship_class_idx]

    if full_reset_run:
        score = 0
        total_found = 0
        combo = 1
        combo_timer = 0.0

    campaign_intro_timer = 3.0 if show_intro else 0.0
    planet_drawer_open = False
    deactivate_mouse_joystick()

    ship.update(singularity.x - 360, singularity.y - 210)
    velocity.update(0, 0)
    heading = 0.0

    max_hull = round(100.0 * sc["hull_mult"] + (upgrades["hull"]["level"] - 1) * 25.0)
    hull = float(max_hull)
    shield_hp = 0.0
    invuln_timer = 2.0
    enemy_spawn_timer = 1.2

    level_found = 0
    mission_kills = 0
    mission_green_kills = 0
    mission_red_kills = 0
    mission_damage_taken = 0.0
    mission_elapsed = 0.0
    event_timer = 20.0

    overdrive_timer = 0.0
    magnet_timer = 0.0
    quantum_speed_timer = 0.0
    time_freeze_timer = 0.0
    double_reward_timer = 0.0

    enemy_bolts.clear()
    missiles.clear()
    lasers.clear()
    enemies.clear()
    particles.clear()
    shockwaves.clear()
    floating_texts.clear()
    pickups.clear()
    boss = None

    for i in range(len(planets)):
        secured_worlds[i] = False
        world_charge[i] = 0.0

    # Optional bonus reality beacons across the arena
    objects.clear()
    rng = random.Random(199999 + mission_i * 97)
    num_beacons = 6
    for b_idx in range(num_beacons):
        name = beacon_names[b_idx % len(beacon_names)]
        ang = (b_idx / num_beacons) * math.tau + 0.35 + mission_i * 0.25
        dist = rng.randint(250, 315)
        ox = max(area.left + 55, min(area.right - 55, singularity.x + math.cos(ang) * dist * 1.65))
        oy = max(area.top + 55, min(area.bottom - 55, singularity.y + math.sin(ang) * dist))
        objects.append({
            "pos": pygame.Vector2(ox, oy),
            "radius": rng.randint(13, 17),
            "name": name,
            "color": beacon_colors[(b_idx + mission_i) % len(beacon_colors)],
            "found": False,
            "charge": 0.0
        })

    # Optional Hidden Exploration Anomaly Caches
    hidden_caches.clear()
    cache_spots = [
        (area.left + 72, area.top + 78),
        (area.right - 72, area.top + 78),
        (area.right - 72, area.bottom - 78),
    ]
    for c_idx, (cx_p, cy_p) in enumerate(cache_spots):
        hidden_caches.append({
            "pos": pygame.Vector2(cx_p + rng.randint(-20, 20), cy_p + rng.randint(-20, 20)),
            "collected": False,
            "revealed": False,
            "shards": 25 + mission_i * 5,
            "label": f"VOID CACHE #{c_idx + 1}"
        })

    initial_enemies = min(4, 3 + mission_i // 2)
    for _ in range(initial_enemies):
        spawn_enemy()

    if m.get("mode") == "endgame":
        spawn_doom_boss()

    game_state = "PLAYING"
    overlay_screen = None
    play_sfx(SFX_STABILIZE)


def check_enemy_quotas_met():
    m = missions[mission_i]
    green_ok = mission_green_kills >= m.get("green_target", 0)
    red_ok = mission_red_kills >= m.get("red_target", 0)
    return green_ok and red_ok


def check_mission_objective_complete():
    m = missions[mission_i]
    if not check_enemy_quotas_met():
        return False
    if m.get("boss") and boss is not None:
        return False
    return True


def check_mission_bonus_achieved():
    m = missions[mission_i]
    if mission_i == 0:
        return hull >= max_hull * 0.90
    elif mission_i == 1:
        return hull >= max_hull * 0.85
    elif mission_i == 2:
        return hull >= max_hull * 0.80
    elif mission_i == 3:
        return all(c["collected"] for c in hidden_caches)
    else:
        return save_data["highest_combo"] >= 6 or combo >= 6


def complete_current_mission():
    global shards, score, game_state, last_mission_summary
    deactivate_mouse_joystick()
    m = missions[mission_i]
    diff = get_diff()
    bonus_ok = check_mission_bonus_achieved()
    base_shards = m.get("reward_shards", 50)
    bonus_shards = 35 if bonus_ok else 0
    total_reward_shards = base_shards + bonus_shards
    mission_score_gain = round((500 + (300 if bonus_ok else 0)) * diff["score_mult"])

    shards += total_reward_shards
    score += mission_score_gain

    if mission_damage_taken <= 0.01:
        unlock_achievement("flawless")

    if bonus_ok and mission_damage_taken < max_hull * 0.25:
        rank = "S"
    elif bonus_ok or mission_damage_taken < max_hull * 0.50:
        rank = "A"
    elif hull > max_hull * 0.25:
        rank = "B"
    else:
        rank = "C"

    rec_key = str(mission_i)
    prev = save_data["mission_records"].get(rec_key, {})
    best_score = max(score, prev.get("best_score", 0))
    prev_time = prev.get("best_time", 9999.0)
    best_time = min(round(mission_elapsed, 1), prev_time)
    rank_order = {"S": 4, "A": 3, "B": 2, "C": 1}
    best_rank = rank if rank_order[rank] >= rank_order.get(prev.get("rank", "C"), 0) else prev.get("rank", rank)

    save_data["mission_records"][rec_key] = {
        "best_score": best_score,
        "best_time": best_time,
        "rank": best_rank,
        "bonus": bonus_ok or prev.get("bonus", False)
    }

    if mission_i not in save_data["completed_missions"]:
        save_data["completed_missions"].append(mission_i)

    has_next = (mission_i + 1 < len(missions))
    if has_next:
        save_data["unlocked_missions"] = max(save_data["unlocked_missions"], mission_i + 2)
    else:
        unlock_achievement("campaign_clear")

    sync_save_progress()

    completed_lines = []
    if m.get("green_target", 0) > 0:
        completed_lines.append(f"Green Enemies Defeated: {min(mission_green_kills, m['green_target'])} / {m['green_target']}")
    if m.get("red_target", 0) > 0:
        completed_lines.append(f"Red Enemies Defeated: {min(mission_red_kills, m['red_target'])} / {m['red_target']}")
    if m.get("boss"):
        completed_lines.append(f"{m.get('boss_name', 'Boss')} Defeated!")

    last_mission_summary = {
        "mission_num": mission_i + 1,
        "mission_title": m["title"],
        "completed_summary": "   •   ".join(completed_lines),
        "score_earned": score,
        "mission_bonus_score": mission_score_gain,
        "base_shards": base_shards,
        "bonus_shards": bonus_shards,
        "bonus_achieved": bonus_ok,
        "bonus_desc": m["bonus_desc"],
        "rank": rank,
        "time_taken": round(mission_elapsed, 1),
        "kills": mission_kills,
        "has_next": has_next,
        "next_title": missions[mission_i + 1]["title"] if has_next else "All 5 Game Missions Complete",
    }

    add_shockwave(ship, DOOM_GREEN, 200)
    play_sfx(SFX_ULT)
    game_state = "MISSION_COMPLETE" if has_next else "VICTORY"


def sync_save_progress():
    save_data["shards"] = shards
    save_data["selected_ship"] = ship_class_idx
    save_data["career_score"] = max(save_data["career_score"], score)
    for k, u in upgrades.items():
        save_data["upgrades"][k] = u["level"]
    check_progression_unlocks()
    write_save_data(save_data)


# =====================================================================
# UNRESTRICTED WEAPONS, UPGRADES & ULTIMATE ABILITIES
# =====================================================================
def fire_repulsors():
    global fire_cd, shot_counter
    if fire_cd > 0:
        return
    sc = SHIP_CLASSES[ship_class_idx]
    lvl = upgrades["repulsor"]["level"]
    base_cd = max(0.075, 0.15 - lvl * 0.014)
    fire_cd = base_cd * (0.55 if overdrive_timer > 0 else 1.0)
    shot_counter += 1

    forward = pygame.Vector2(1, 0).rotate(-heading)
    right = pygame.Vector2(0, 1).rotate(-heading)
    offsets = [-8, 8] if lvl == 1 else ([-10, 0, 10] if lvl == 2 else [-13, -4.5, 4.5, 13])
    dmg = 1.05 + (lvl - 1) * 0.28

    bolt_style = "standard"
    if sc["key"] == "strange":
        bolt_style = "eldritch"
        play_sfx(SFX_ARCANE)
    elif sc["key"] == "thor":
        bolt_style = "lightning"
        play_sfx(SFX_THUNDER)
    elif sc["key"] == "omega_prime":
        bolt_style = "omega"
        play_sfx(SFX_ARCANE)
    else:
        play_sfx(SFX_LASER)

    for side in offsets:
        muzzle = ship + forward * 18 + right * side
        lasers.append({
            "pos": pygame.Vector2(muzzle),
            "vel": forward * 720 + velocity * 0.25,
            "dmg": dmg,
            "life": 1.25,
            "style": bolt_style,
            "bounces": 1 if bolt_style in ("eldritch", "omega") else 0,
            "pierce": False
        })

    if sc["key"] == "stark" and shot_counter % 5 == 0:
        lasers.append({
            "pos": ship + forward * 24,
            "vel": forward * 880,
            "dmg": dmg * 2.4,
            "life": 1.1,
            "style": "rt_beam",
            "bounces": 0,
            "pierce": True
        })


def fire_missile():
    global missile_cd
    if missile_cd > 0:
        return
    sc = SHIP_CLASSES[ship_class_idx]
    lvl = upgrades["missile"]["level"]
    missile_cd = 0.28

    forward = pygame.Vector2(1, 0).rotate(-heading)
    count = lvl + (1 if sc["key"] in ("stark", "omega_prime") else 0)
    targets = list(enemies)
    for i in range(count):
        spread = (i - (count - 1) / 2.0) * 13.0
        dir_v = forward.rotate(spread)
        tgt = targets[i % len(targets)] if targets else None
        missiles.append({
            "pos": ship + dir_v * 22,
            "vel": dir_v * 410,
            "target": tgt,
            "dmg": 6.0 + lvl * 1.6,
            "life": 2.8
        })
    play_sfx(SFX_MISSILE)


def trigger_ultimate():
    global ult_cd, invuln_timer, boss, hull, time_freeze_timer, overdrive_timer
    if ult_cd > 0:
        return
    sc = SHIP_CLASSES[ship_class_idx]
    ult_cd = 0.65
    invuln_timer = 1.8
    trigger_shake(0.42)
    enemy_bolts.clear()
    play_sfx(SFX_ULT)

    if sc["key"] == "strange":
        time_freeze_timer = 4.5
        add_shockwave(ship, DOOM_GREEN, 310)
        add_floating_text(ship, "CRIMSON BANDS — TIME FROZEN!", DOOM_GREEN)
        for en in enemies[:]:
            en["hp"] -= 6
            en["hit_flash"] = 0.25
            if en["hp"] <= 0:
                handle_enemy_destroyed(en)
        if boss is not None and not boss.get("shielded"):
            boss["hp"] -= 35
            boss["hit_flash"] = 0.3
    elif sc["key"] == "thor":
        hull = min(max_hull, hull + 25.0)
        overdrive_timer = max(overdrive_timer, 6.0)
        add_shockwave(ship, ARC_BLUE, 310)
        add_floating_text(ship, "BIFROST TEMPEST!", ARC_BLUE)
        for en in enemies[:]:
            spawn_explosion(en["pos"], (ARC_BLUE, WHITE, STARK_GOLD), 20, 1.2)
            en["hp"] -= 12
            if en["hp"] <= 0:
                handle_enemy_destroyed(en)
    else:
        add_shockwave(ship, ARC_BLUE, 320)
        add_shockwave(ship, STARK_GOLD, 240)
        add_floating_text(ship, f"{sc['ult_name']}!", ARC_BLUE)
        for en in enemies[:]:
            en["hp"] -= 14
            if en["hp"] <= 0:
                handle_enemy_destroyed(en)
        if boss is not None and not boss.get("shielded"):
            boss["hp"] -= 50
            boss["hit_flash"] = 0.35
            spawn_explosion(boss["pos"], (ARC_BLUE, STARK_GOLD), 28, 1.3)


def buy_upgrade(key):
    global shards, max_hull, hull, hangar_feedback, hangar_feedback_color, hangar_feedback_timer
    if key not in upgrades:
        return False
    u = upgrades[key]
    cost = upgrade_cost(key)
    if u["level"] >= u["max"]:
        hangar_feedback = f"{u['name']} is already at MAX Level ({u['max']}/{u['max']})!"
        hangar_feedback_color = ARC_BLUE
        hangar_feedback_timer = 3.0
        play_sfx(SFX_CLICK)
        return False
    if shards < cost:
        hangar_feedback = f"Insufficient Shards! Need {cost} ◈ (You have {shards} ◈)."
        hangar_feedback_color = STARK_RED
        hangar_feedback_timer = 3.0
        play_sfx(SFX_HIT)
        return False

    shards -= cost
    u["level"] += 1
    if key == "hull":
        recompute_player_hull(heal_full=True)
    hangar_feedback = f"Upgraded {u['name']} to Level {u['level']}/{u['max']}! (-{cost} ◈)"
    hangar_feedback_color = DOOM_GREEN
    hangar_feedback_timer = 3.2
    play_sfx(SFX_PICKUP)
    sync_save_progress()
    return True


def handle_enemy_destroyed(en, method="laser"):
    global score, shards, mission_kills, mission_green_kills, mission_red_kills
    if en not in enemies:
        return
    enemies.remove(en)
    diff = get_diff()
    rew_mult = 2 if double_reward_timer > 0 else 1
    base_pts = {"scout": 120, "cruiser": 220, "saboteur": 180, "red_cruiser": 250, "elite": 550}.get(en["type"], 150)
    base_shd = {"scout": 8,   "cruiser": 14,  "saboteur": 12,  "red_cruiser": 16,  "elite": 35}.get(en["type"], 10)
    pts = round(base_pts * combo * diff["score_mult"] * rew_mult)
    drop_s = base_shd * rew_mult

    score += pts
    shards += drop_s
    mission_kills += 1
    save_data["total_kills"] += 1

    # Count enemy color accurately from authoritative color_tag
    if en.get("color_tag") == "red":
        mission_red_kills += 1
    else:
        mission_green_kills += 1

    increment_combo(2 if en["elite"] else 1)

    exp_cols = (STARK_RED, STARK_GOLD, WHITE) if en.get("color_tag") == "red" else (DOOM_GREEN, STARK_GOLD, WHITE)
    spawn_explosion(en["pos"], exp_cols, 30 if en["elite"] else 20, 1.25 if en["elite"] else 1.05)
    add_shockwave(en["pos"], STARK_RED if en.get("color_tag") == "red" else DOOM_GREEN, 80 if en["elite"] else 54)
    tag = "RED ENEMY! " if en.get("color_tag") == "red" else "GREEN ENEMY! "
    add_floating_text(en["pos"], f"{tag}+{pts} (+{drop_s} ◈)", STARK_GOLD if en["elite"] else (STARK_RED if en.get("color_tag") == "red" else DOOM_GREEN))
    play_sfx(SFX_EXPLODE)
    trigger_shake(0.22 if en["elite"] else 0.13)

    drop_chance = 1.0 if en["elite"] else 0.42
    if random.random() < drop_chance:
        ptype = random.choices(["repair", "overdrive", "magnet", "shield"], weights=[45, 25, 15, 15])[0]
        pickups.append({"pos": pygame.Vector2(en["pos"]), "type": ptype, "life": 13.0})


# =====================================================================
# DRAWING HELPERS & UI WIDGETS
# =====================================================================
def text(t, x, y, c=WHITE, f=font_body, max_w=None):
    s = str(t)
    if max_w is not None and f.size(s)[0] > max_w:
        while len(s) > 1 and f.size(s + "…")[0] > max_w:
            s = s[:-1]
        s += "…"
    canvas.blit(f.render(s, True, c), (int(x), int(y)))


def text_center(t, cx, cy, c=WHITE, f=font_title, max_w=None):
    s = str(t)
    if max_w is not None and f.size(s)[0] > max_w:
        while len(s) > 1 and f.size(s + "…")[0] > max_w:
            s = s[:-1]
        s += "…"
    surf = f.render(s, True, c)
    canvas.blit(surf, surf.get_rect(center=(int(cx), int(cy))))


def draw_button(rect, label, mouse_v, accent=DOOM_GREEN, active=False, enabled=True, sublabel=None):
    hovered = enabled and rect.collidepoint(mouse_v)
    bg_col = (22, 54, 48) if (hovered or active) else (13, 28, 30)
    if not enabled:
        bg_col = (16, 22, 24)
    border_col = accent if (hovered or active) else (BORDER if enabled else (42, 54, 56))
    pygame.draw.rect(canvas, bg_col, rect, border_radius=10)
    pygame.draw.rect(canvas, border_col, rect, 2 if (hovered or active) else 1, border_radius=10)
    lbl_col = (accent if hovered else WHITE) if enabled else (130, 148, 146)
    if sublabel:
        text(label, rect.x + 16, rect.y + 8, lbl_col, font_btn, max_w=rect.width - 32)
        text(sublabel, rect.x + 16, rect.y + 31, LIGHT_GREY if enabled else (115, 132, 130), font_small, max_w=rect.width - 32)
    else:
        text_center(label, rect.centerx, rect.centery, lbl_col, font_btn, max_w=rect.width - 20)
    return hovered


def world_pos(i):
    p = planets[i]
    r = p["orbit"] * 0.94 * zoom
    return singularity.x + math.cos(angles[i]) * r * 1.25, singularity.y + math.sin(angles[i]) * r * 0.88


def rot_pts(center, pts, deg):
    return [(int(center.x + v.rotate(-deg).x), int(center.y + v.rotate(-deg).y)) for v in pts]


def draw_starfighter_rocket(pos, deg, thrusting, boosting):
    if game_state == "DESTROYED":
        return
    sc = SHIP_CLASSES[ship_class_idx]
    c = pygame.Vector2(pos)
    forward = pygame.Vector2(1, 0).rotate(-deg)
    right = pygame.Vector2(0, 1).rotate(-deg)

    if thrusting or boosting:
        flame_len = random.uniform(26, 38) if boosting else random.uniform(14, 22)
        flame_w = 5.5 if boosting else 3.5
        for side in (-6.5, 6.5):
            nozzle = c - forward * 16 + right * side
            tip = nozzle - forward * flame_len
            p_l = nozzle + right * flame_w
            p_r = nozzle - right * flame_w
            outer_col = STARK_GOLD if boosting else (255, 130, 45)
            inner_col = ARC_BLUE if boosting else (255, 240, 175)
            pygame.draw.polygon(canvas, outer_col, [(int(p_l.x), int(p_l.y)), (int(tip.x), int(tip.y)), (int(p_r.x), int(p_r.y))])
            mid_tip = nozzle - forward * (flame_len * 0.58)
            pygame.draw.line(canvas, inner_col, (int(nozzle.x), int(nozzle.y)), (int(mid_tip.x), int(mid_tip.y)), 3)

    rear_wings = [
        pygame.Vector2(4, -5), pygame.Vector2(-13, -21), pygame.Vector2(-19, -18),
        pygame.Vector2(-14, -5), pygame.Vector2(-14, 5), pygame.Vector2(-19, 18),
        pygame.Vector2(-13, 21), pygame.Vector2(4, 5),
    ]
    pygame.draw.polygon(canvas, sc["primary"], rot_pts(c, rear_wings, deg))
    pygame.draw.polygon(canvas, sc["trim"], rot_pts(c, rear_wings, deg), 2)

    canards = [
        pygame.Vector2(17, -3), pygame.Vector2(9, -11), pygame.Vector2(6, -9),
        pygame.Vector2(11, -3), pygame.Vector2(11, 3), pygame.Vector2(6, 9),
        pygame.Vector2(9, 11), pygame.Vector2(17, 3),
    ]
    pygame.draw.polygon(canvas, (42, 68, 82), rot_pts(c, canards, deg))
    pygame.draw.polygon(canvas, ARC_BLUE, rot_pts(c, canards, deg), 1)

    hull_pts = [
        pygame.Vector2(29, 0), pygame.Vector2(19, -5), pygame.Vector2(4, -7),
        pygame.Vector2(-15, -6), pygame.Vector2(-18, 0), pygame.Vector2(-15, 6),
        pygame.Vector2(4, 7), pygame.Vector2(19, 5),
    ]
    pygame.draw.polygon(canvas, (34, 52, 66), rot_pts(c, hull_pts, deg))
    pygame.draw.polygon(canvas, WHITE, rot_pts(c, hull_pts, deg), 2)

    nose_pts = [pygame.Vector2(29, 0), pygame.Vector2(19, -5), pygame.Vector2(19, 5)]
    pygame.draw.polygon(canvas, sc["trim"], rot_pts(c, nose_pts, deg))

    canopy = [pygame.Vector2(16, 0), pygame.Vector2(8, -3.5), pygame.Vector2(5, 0), pygame.Vector2(8, 3.5)]
    pygame.draw.polygon(canvas, sc["cockpit"], rot_pts(c, canopy, deg))

    reactor_pos = c - forward * 3
    pygame.draw.circle(canvas, ARC_BLUE, (int(reactor_pos.x), int(reactor_pos.y)), 4)
    pygame.draw.circle(canvas, WHITE, (int(reactor_pos.x), int(reactor_pos.y)), 2)

    if invuln_timer > 0 or boosting or shield_hp > 0 or overdrive_timer > 0:
        shield_col = STARK_GOLD if overdrive_timer > 0 else (ARC_BLUE if (boosting or shield_hp > 0) else DOOM_GREEN)
        pygame.draw.circle(canvas, shield_col, (int(c.x), int(c.y)), 31, 2 if shield_hp > 0 else 1)


def draw_doombot(en):
    c = en["pos"]
    deg = en["angle"]
    is_red = (en.get("color_tag") == "red")
    sc = 1.50 if en["elite"] else (1.30 if en["type"] in ("cruiser", "red_cruiser") else 1.05)
    body = [
        pygame.Vector2(16 * sc, 0), pygame.Vector2(6 * sc, -12 * sc),
        pygame.Vector2(-10 * sc, -14 * sc), pygame.Vector2(-15 * sc, -5 * sc),
        pygame.Vector2(-11 * sc, 0), pygame.Vector2(-15 * sc, 5 * sc),
        pygame.Vector2(-10 * sc, 14 * sc), pygame.Vector2(6 * sc, 12 * sc),
    ]
    if en["hit_flash"] > 0:
        fill_col = WHITE
        edge_col = STARK_GOLD
    elif is_red:
        fill_col = (76, 20, 28)
        edge_col = STARK_RED
    else:
        fill_col = (18, 56, 38)
        edge_col = DOOM_GREEN

    pygame.draw.polygon(canvas, fill_col, rot_pts(c, body, deg))
    pygame.draw.polygon(canvas, edge_col, rot_pts(c, body, deg), 2)
    visor = [pygame.Vector2(11 * sc, 0), pygame.Vector2(4 * sc, -4 * sc), pygame.Vector2(4 * sc, 4 * sc)]
    pygame.draw.polygon(canvas, (255, 215, 215) if is_red else (220, 255, 230), rot_pts(c, visor, deg))

    if en["hp"] < en["max_hp"] or en["elite"]:
        bw = int(32 * sc)
        ratio = max(0.0, en["hp"] / en["max_hp"])
        pygame.draw.rect(canvas, (40, 20, 20), (int(c.x - bw / 2), int(c.y - 25 * sc), bw, 4))
        pygame.draw.rect(canvas, STARK_RED if is_red else DOOM_GREEN, (int(c.x - bw / 2), int(c.y - 25 * sc), int(bw * ratio), 4))


def draw_doom_boss():
    if boss is None:
        return
    c = boss["pos"]
    deg = boss["beam_angle"]
    pts = []
    for k in range(8):
        r = 54 if k % 2 == 0 else 40
        pts.append(pygame.Vector2(r, 0).rotate(k * 45))
    fill = WHITE if boss["hit_flash"] > 0 else (14, 38, 28)
    pygame.draw.polygon(canvas, fill, rot_pts(c, pts, deg))
    pygame.draw.polygon(canvas, DOOM_GREEN, rot_pts(c, pts, deg), 3)
    pygame.draw.circle(canvas, STARK_GOLD, (int(c.x), int(c.y)), 25, 2)
    pygame.draw.circle(canvas, STARK_RED if boss.get("shielded") else DOOM_GREEN, (int(c.x), int(c.y)), 12)
    if boss.get("shielded"):
        pygame.draw.circle(canvas, ARC_BLUE, (int(c.x), int(c.y)), 64, 2)

    bw = 460
    bx = area.centerx - bw // 2
    by = area.top + 12
    pygame.draw.rect(canvas, (28, 12, 16), (bx, by, bw, 24), border_radius=6)
    ratio = max(0.0, boss["hp"] / boss["max_hp"])
    pygame.draw.rect(canvas, ARC_BLUE if boss.get("shielded") else STARK_RED, (bx, by, int(bw * ratio), 24), border_radius=6)
    pygame.draw.rect(canvas, STARK_GOLD, (bx, by, bw, 24), 1, border_radius=6)
    lbl = f"{boss['name']} — {'SHIELDED (DEFEAT ENEMY QUOTA FIRST)' if boss.get('shielded') else f'{int(ratio * 100)}%'}"
    text_center(lbl, bx + bw // 2, by + 12, WHITE, font_tiny)


# =====================================================================
# MENU & MODAL SCREENS (Strict Non-Overlapping Layout & Hierarchy)
# =====================================================================
def draw_instructions_screen():
    shade = pygame.Surface((VIRTUAL_W, VIRTUAL_H), pygame.SRCALPHA)
    shade.fill((3, 8, 12, 224))
    canvas.blit(shade, (0, 0))

    panel = pygame.Rect(VIRTUAL_W // 2 - 470, 38, 940, 692)
    pygame.draw.rect(canvas, PANEL, panel, border_radius=18)
    pygame.draw.rect(canvas, DOOM_GREEN, panel, 2, border_radius=18)

    text_center("AVENGERS: DOOMSDAY", panel.centerx, panel.y + 38, DOOM_GREEN, font_hero)
    text_center("COMPLETE FLIGHT & COMBAT INSTRUCTIONS", panel.centerx, panel.y + 78, STARK_GOLD, font_h2)
    pygame.draw.line(canvas, BORDER, (panel.x + 36, panel.y + 102), (panel.right - 36, panel.y + 102))

    sections = [
        ("MISSION & GAMEPLAY OBJECTIVE", DOOM_GREEN, [
            "Pilot your Avengers starfighter across 5 escalating Multiverse missions to halt Doctor Doom's incursion.",
            "Eliminate the required Green and Red Doombots shown in the top HUD bar, then defeat sector bosses.",
            "Orbit near Multiverse worlds to stabilize them for instant health repairs, shields, shards, and combat buffs.",
        ]),
        ("FLIGHT & MOUSE JOYSTICK CONTROLS", ARC_BLUE, [
            "Keyboard Flight: W / Up Arrow (Thrust), S / Down Arrow (Brake), A / D or Left / Right (Turn), Left Shift (Boost).",
            "Dynamic Mouse Joystick: Left-click and hold anywhere in the play area to spawn the joystick and drag to steer.",
            "Releasing the Left Mouse Button immediately deactivates the joystick and stops joystick thrust.",
        ]),
        ("WEAPONS, ABILITIES & HANGAR UPGRADES", STARK_GOLD, [
            "Weapons: Spacebar or Left-Click in space fires Repulsors; E or Right-Click launches Homing Arc-Missiles.",
            "Ultimate & Systems: Press Q for your starfighter's Ultimate Ability; press B anytime to open the Hangar.",
            "Controls & Screen: Press ESC to Pause, M to Mute Audio, and F11 to toggle Windowed / Borderless / Fullscreen.",
        ]),
    ]

    sy = panel.y + 118
    for sec_title, sec_col, bullets in sections:
        box = pygame.Rect(panel.x + 36, sy, panel.width - 72, 152)
        pygame.draw.rect(canvas, PANEL_ALT, box, border_radius=12)
        pygame.draw.rect(canvas, BORDER, box, 1, border_radius=12)
        text(sec_title, box.x + 18, box.y + 12, sec_col, font_btn)
        by = box.y + 42
        for line in bullets:
            text(f"•  {line}", box.x + 18, by, WHITE, font_body, max_w=box.width - 36)
            by += 32
        sy += 166

    prompt_rect = pygame.Rect(panel.x + 160, panel.bottom - 68, panel.width - 320, 48)
    pulse_col = DOOM_GREEN if int(sim_time * 3) % 2 == 0 else STARK_GOLD
    pygame.draw.rect(canvas, (14, 42, 36), prompt_rect, border_radius=12)
    pygame.draw.rect(canvas, pulse_col, prompt_rect, 2, border_radius=12)
    text_center("PRESS ENTER TO START", prompt_rect.centerx, prompt_rect.centery, WHITE, font_btn)


def draw_main_menu(mouse_v):
    shade = pygame.Surface((VIRTUAL_W, VIRTUAL_H), pygame.SRCALPHA)
    shade.fill((3, 8, 12, 210))
    canvas.blit(shade, (0, 0))

    panel = pygame.Rect(VIRTUAL_W // 2 - 420, 46, 840, 676)
    pygame.draw.rect(canvas, PANEL, panel, border_radius=18)
    pygame.draw.rect(canvas, BORDER, panel, 2, border_radius=18)

    text_center("AVENGERS: DOOMSDAY", panel.centerx, panel.y + 42, DOOM_GREEN, font_hero)
    text_center("MULTIVERSE ARCADE SHOOTER", panel.centerx, panel.y + 82, STARK_GOLD, font_h2)

    sc = SHIP_CLASSES[ship_class_idx]
    diff = get_diff()
    stat_str = f"SHIP: {sc['name']}   |   DIFFICULTY: {diff['name']}   |   SHARDS: {shards} ◈   |   HIGH SCORE: {save_data['career_score']:06d}"
    text_center(stat_str, panel.centerx, panel.y + 114, ARC_BLUE, font_small)
    pygame.draw.line(canvas, BORDER, (panel.x + 36, panel.y + 134), (panel.right - 36, panel.y + 134))

    has_save = has_saved_progress()
    next_unlocked = min(len(missions), max(1, save_data.get("unlocked_missions", 1)))

    rects = {}
    bx = panel.x + 42
    bw = panel.width - 84
    col_w = (bw - 18) // 2
    by = panel.y + 150

    r_new = pygame.Rect(bx, by, col_w, 66)
    draw_button(
        r_new,
        "NEW GAME",
        mouse_v,
        accent=DOOM_GREEN,
        sublabel="Start fresh from Mission 1 (keeps settings)"
    )
    rects["new_game"] = r_new

    r_cont = pygame.Rect(bx + col_w + 18, by, col_w, 66)
    cont_sub = (
        f"Resume Mission {next_unlocked}: {missions[next_unlocked - 1]['title']}"
        if has_save else
        "No previous save found"
    )
    draw_button(
        r_cont,
        "CONTINUE GAME",
        mouse_v,
        accent=STARK_GOLD,
        enabled=has_save,
        sublabel=cont_sub
    )
    rects["continue_game"] = r_cont
    by += 82

    grid_items = [
        ("missions",     "MISSION SELECT",       "Choose any unlocked mission & difficulty", DOOM_GREEN),
        ("hangar",       "STARFIGHTER HANGAR",   "Select starfighter & upgrade systems",    STARK_GOLD),
        ("achievements", "ACHIEVEMENTS",         f"{len(save_data['achievements'])}/{len(ACHIEVEMENTS_DEF)} Unlocked • {save_data['total_kills']} Kills", ARC_BLUE),
        ("settings",     "SETTINGS",             "Screen mode, resolution, audio & keys",   ARC_BLUE),
        ("credits",      "MULTIVERSE INFO",      "Realities, controls & game guide",        DOOM_GREEN),
        ("quit",         "QUIT GAME",            "Save progress and exit to desktop",       STARK_RED),
    ]

    for idx, (key, title, sub, acc) in enumerate(grid_items):
        col = idx % 2
        row = idx // 2
        rx = bx + col * (col_w + 18)
        ry = by + row * 72
        r = pygame.Rect(rx, ry, col_w, 60)
        draw_button(r, title, mouse_v, accent=acc, sublabel=sub)
        rects[key] = r

    return rects


def draw_mission_select(mouse_v):
    shade = pygame.Surface((VIRTUAL_W, VIRTUAL_H), pygame.SRCALPHA)
    shade.fill((3, 8, 12, 220))
    canvas.blit(shade, (0, 0))

    panel = pygame.Rect(VIRTUAL_W // 2 - 440, 60, 880, 648)
    pygame.draw.rect(canvas, PANEL, panel, border_radius=18)
    pygame.draw.rect(canvas, DOOM_GREEN, panel, 2, border_radius=18)

    text("MISSION SELECT", panel.x + 30, panel.y + 22, DOOM_GREEN, font_title)
    diff = get_diff()
    diff_rect = pygame.Rect(panel.right - 290, panel.y + 18, 260, 40)
    draw_button(diff_rect, f"DIFFICULTY: {diff['name']}", mouse_v, accent=STARK_GOLD)

    m_rects = []
    y = panel.y + 76
    for idx, m in enumerate(missions):
        unlocked = (idx + 1) <= save_data["unlocked_missions"]
        completed = idx in save_data["completed_missions"]
        rec = save_data["mission_records"].get(str(idx), {})
        r = pygame.Rect(panel.x + 30, y, panel.width - 60, 90)
        status_tag = " [CLEARED]" if completed else (" [UNLOCKED]" if unlocked else "")
        draw_button(
            r,
            f"{m['title']}{status_tag}" if unlocked else f"Mission {idx + 1}: LOCKED",
            mouse_v,
            accent=DOOM_GREEN if completed else (STARK_GOLD if unlocked else BORDER),
            enabled=unlocked,
            sublabel=f"Objective: {m['objective_short']}  |  Reward: +{m['reward_shards']} ◈" if unlocked else "Complete previous mission to unlock"
        )
        if unlocked:
            rank = rec.get("rank", "—")
            bscore = rec.get("best_score", 0)
            btime = rec.get("best_time", 0.0)
            r_col = DOOM_GREEN if rank in ("S", "A") else (STARK_GOLD if rank == "B" else LIGHT_GREY)
            text(f"RANK: {rank}", r.right - 205, r.y + 14, r_col, font_btn)
            text(f"BEST: {bscore:05d} | {btime:.1f}s" if bscore > 0 else "READY TO LAUNCH", r.right - 205, r.y + 44, ARC_BLUE, font_small)
        m_rects.append((r, unlocked))
        y += 98

    back_rect = pygame.Rect(panel.x + 30, panel.bottom - 54, 210, 40)
    draw_button(back_rect, "← BACK TO MENU", mouse_v, accent=STARK_RED)
    return {"missions": m_rects, "diff": diff_rect, "back": back_rect}


def draw_hangar_overlay(mouse_v):
    global hangar_feedback_timer
    shade = pygame.Surface((VIRTUAL_W, VIRTUAL_H), pygame.SRCALPHA)
    shade.fill((3, 8, 12, 232))
    canvas.blit(shade, (0, 0))

    panel = pygame.Rect(VIRTUAL_W // 2 - 495, 44, 990, 680)
    pygame.draw.rect(canvas, PANEL, panel, border_radius=18)
    pygame.draw.rect(canvas, STARK_GOLD, panel, 2, border_radius=18)

    # Header Bar
    text("STARFIGHTER HANGAR & ARMORY", panel.x + 28, panel.y + 18, STARK_GOLD, font_title)
    shard_badge = pygame.Rect(panel.right - 290, panel.y + 16, 262, 40)
    pygame.draw.rect(canvas, (14, 34, 38), shard_badge, border_radius=10)
    pygame.draw.rect(canvas, ARC_BLUE, shard_badge, 1, border_radius=10)
    text_center(f"SHARDS AVAILABLE: {shards} ◈", shard_badge.centerx, shard_badge.centery, ARC_BLUE, font_btn)

    # Feedback Message Strip (Success / Insufficient Shards / Max Level)
    fb_rect = pygame.Rect(panel.x + 28, panel.y + 66, panel.width - 56, 32)
    pygame.draw.rect(canvas, (13, 28, 30), fb_rect, border_radius=8)
    pygame.draw.rect(canvas, hangar_feedback_color if hangar_feedback_timer > 0 else BORDER, fb_rect, 1, border_radius=8)
    if hangar_feedback_timer > 0 and hangar_feedback:
        text_center(hangar_feedback, fb_rect.centerx, fb_rect.centery, hangar_feedback_color, font_small, max_w=fb_rect.width - 24)
    else:
        active_ship = SHIP_CLASSES[ship_class_idx]
        text_center(f"ACTIVE STARFIGHTER: {active_ship['name']}  •  Click a ship card to equip or click UPGRADE to enhance systems",
                    fb_rect.centerx, fb_rect.centery, LIGHT_GREY, font_small, max_w=fb_rect.width - 24)

    # Column Headers
    col_w = 456
    left_x = panel.x + 28
    right_x = panel.x + 506
    section_y = panel.y + 110

    text("1. SELECT STARFIGHTER", left_x, section_y, DOOM_GREEN, font_h2)
    text("2. UPGRADE SHIP SYSTEMS", right_x, section_y, DOOM_GREEN, font_h2)

    # Left Column: Clean, Spacious Ship Cards (ONLY Ship Name + Single-Line Description)
    ship_rects = []
    sy = section_y + 34
    card_h = 112
    card_gap = 12
    for idx, cls in enumerate(SHIP_CLASSES):
        unlocked = cls["key"] in save_data["unlocked_ships"]
        r = pygame.Rect(left_x, sy, col_w, card_h)
        sel = (idx == ship_class_idx)
        hovered = unlocked and r.collidepoint(mouse_v)

        bg_col = (18, 52, 42) if sel else ((18, 40, 42) if hovered else (13, 26, 28))
        if not unlocked:
            bg_col = (14, 18, 22)
        border_col = DOOM_GREEN if sel else (STARK_GOLD if hovered else (BORDER if unlocked else (45, 55, 58)))

        pygame.draw.rect(canvas, bg_col, r, border_radius=12)
        pygame.draw.rect(canvas, border_col, r, 2 if (sel or hovered) else 1, border_radius=12)

        # Ship Color Emblem
        emblem_cx = r.x + 26
        emblem_cy = r.y + 34
        pygame.draw.circle(canvas, cls["primary"], (emblem_cx, emblem_cy), 13)
        pygame.draw.circle(canvas, cls["trim"], (emblem_cx, emblem_cy), 13, 2)

        # Ship Name (Clipped strictly inside card bounds)
        name_col = DOOM_GREEN if sel else (WHITE if unlocked else (145, 160, 158))
        name_max_w = r.width - 175 if sel else r.width - 70
        text(cls["name"], r.x + 48, r.y + 18, name_col, font_btn, max_w=name_max_w)

        # Selected Badge on Top-Right of Card
        if sel:
            badge_r = pygame.Rect(r.right - 114, r.y + 14, 100, 26)
            pygame.draw.rect(canvas, (14, 68, 46), badge_r, border_radius=6)
            pygame.draw.rect(canvas, DOOM_GREEN, badge_r, 1, border_radius=6)
            text_center("SELECTED", badge_r.centerx, badge_r.centery, DOOM_GREEN, font_tiny)
        elif not unlocked:
            badge_r = pygame.Rect(r.right - 96, r.y + 14, 82, 26)
            pygame.draw.rect(canvas, (38, 24, 28), badge_r, border_radius=6)
            text_center("LOCKED", badge_r.centerx, badge_r.centery, STARK_RED, font_tiny)

        # Single-Line Short Description
        desc_line = cls["short_desc"] if unlocked else cls["unlock_req"]
        desc_col = LIGHT_GREY if unlocked else STARK_GOLD
        text(desc_line, r.x + 18, r.y + 66, desc_col, font_small, max_w=r.width - 36)

        ship_rects.append((r, unlocked))
        sy += card_h + card_gap

    # Right Column: Clickable Upgrade Cards + Dedicated Upgrade Purchase Buttons
    upg_rects = []
    uy = section_y + 34
    for key in ("repulsor", "missile", "hull", "tether"):
        u = upgrades[key]
        cost = upgrade_cost(key)
        maxed = u["level"] >= u["max"]
        can_buy = (not maxed) and (shards >= cost)

        r = pygame.Rect(right_x, uy, col_w, card_h)
        btn_r = pygame.Rect(r.right - 168, r.bottom - 44, 154, 32)
        card_hovered = (not maxed) and (r.collidepoint(mouse_v) or btn_r.collidepoint(mouse_v))

        bg_col = (18, 44, 42) if card_hovered else (13, 26, 28)
        border_col = DOOM_GREEN if maxed else (STARK_GOLD if can_buy else BORDER)
        pygame.draw.rect(canvas, bg_col, r, border_radius=12)
        pygame.draw.rect(canvas, border_col, r, 2 if card_hovered else 1, border_radius=12)

        # Row 1: Upgrade Name + Level Badge
        text(u["name"], r.x + 16, r.y + 12, WHITE, font_btn, max_w=r.width - 125)
        lvl_col = DOOM_GREEN if maxed else STARK_GOLD
        lvl_surf = font_btn.render(f"Lv.{u['level']}/{u['max']}", True, lvl_col)
        canvas.blit(lvl_surf, (r.right - 16 - lvl_surf.get_width(), r.y + 12))

        # Row 2: Short Effect Description
        text(u["desc"], r.x + 16, r.y + 40, LIGHT_GREY, font_small, max_w=r.width - 32)

        # Row 3 Left: Level Progress Pips
        for pip in range(u["max"]):
            px = r.x + 16 + pip * 38
            py = r.y + 74
            pygame.draw.rect(canvas, DOOM_GREEN if pip < u["level"] else (26, 48, 46), (px, py, 32, 10), border_radius=3)

        # Row 3 Right: Dedicated Purchase Button
        if maxed:
            pygame.draw.rect(canvas, (14, 58, 42), btn_r, border_radius=8)
            pygame.draw.rect(canvas, DOOM_GREEN, btn_r, 1, border_radius=8)
            text_center("MAX LEVEL", btn_r.centerx, btn_r.centery, DOOM_GREEN, font_tiny)
        elif can_buy:
            b_hovered = btn_r.collidepoint(mouse_v) or r.collidepoint(mouse_v)
            pygame.draw.rect(canvas, (36, 68, 32) if b_hovered else (24, 48, 26), btn_r, border_radius=8)
            pygame.draw.rect(canvas, STARK_GOLD, btn_r, 2 if b_hovered else 1, border_radius=8)
            text_center(f"UPGRADE ({cost} ◈)", btn_r.centerx, btn_r.centery, STARK_GOLD, font_tiny)
        else:
            pygame.draw.rect(canvas, (36, 20, 24), btn_r, border_radius=8)
            pygame.draw.rect(canvas, STARK_RED, btn_r, 1, border_radius=8)
            text_center(f"NEED {cost} ◈", btn_r.centerx, btn_r.centery, STARK_RED, font_tiny)

        upg_rects.append((r, btn_r, key))
        uy += card_h + card_gap

    # Bottom Footer Bar
    close_rect = pygame.Rect(panel.right - 248, panel.bottom - 52, 220, 40)
    draw_button(close_rect, "DONE / RETURN [ESC]", mouse_v, accent=DOOM_GREEN)
    return {"ships": ship_rects, "upgrades": upg_rects, "close": close_rect}


def draw_settings_overlay(mouse_v):
    shade = pygame.Surface((VIRTUAL_W, VIRTUAL_H), pygame.SRCALPHA)
    shade.fill((3, 8, 12, 228))
    canvas.blit(shade, (0, 0))

    panel = pygame.Rect(VIRTUAL_W // 2 - 430, 64, 860, 640)
    pygame.draw.rect(canvas, PANEL, panel, border_radius=18)
    pygame.draw.rect(canvas, ARC_BLUE, panel, 2, border_radius=18)

    text("SETTINGS & CONTROLS", panel.x + 30, panel.y + 20, ARC_BLUE, font_title)

    tabs = ["DISPLAY", "AUDIO", "GAMEPLAY", "CONTROLS"]
    tab_rects = {}
    tx = panel.x + 30
    for tb in tabs:
        r = pygame.Rect(tx, panel.y + 66, 190, 38)
        draw_button(r, tb, mouse_v, accent=STARK_GOLD, active=(settings_tab == tb))
        tab_rects[tb] = r
        tx += 200

    action_rects = {}
    cy = panel.y + 124

    if settings_tab == "DISPLAY":
        mode = settings.get("display_mode", "windowed").upper()
        r_mode = pygame.Rect(panel.x + 30, cy, panel.width - 60, 60)
        draw_button(r_mode, f"SCREEN MODE: {mode}", mouse_v, accent=DOOM_GREEN,
                    sublabel="Switch between Windowed, Borderless, and Fullscreen (Shortcut: F11)")
        action_rects["display_mode"] = r_mode
        cy += 74

        rw, rh = RESOLUTIONS[settings.get("res_index", 1)]
        r_res = pygame.Rect(panel.x + 30, cy, panel.width - 60, 60)
        draw_button(r_res, f"RESOLUTION: {rw} x {rh}", mouse_v, accent=DOOM_GREEN,
                    sublabel="Automatically scales to fit your monitor without stretching or clipping")
        action_rects["resolution"] = r_res
        cy += 74

        r_lbl = pygame.Rect(panel.x + 30, cy, panel.width - 60, 60)
        draw_button(r_lbl, f"WORLD & BEACON LABELS: {'ON' if settings.get('labels', True) else 'OFF'}", mouse_v,
                    accent=DOOM_GREEN, sublabel="Display planet and reality beacon names in space")
        action_rects["labels"] = r_lbl

    elif settings_tab == "AUDIO":
        for key, title in [("master_vol", "MASTER VOLUME"), ("music_vol", "MUSIC VOLUME"), ("sfx_vol", "SOUND EFFECTS VOLUME")]:
            val = settings.get(key, 0.8)
            r_row = pygame.Rect(panel.x + 30, cy, panel.width - 60, 60)
            pygame.draw.rect(canvas, PANEL_ALT, r_row, border_radius=10)
            pygame.draw.rect(canvas, BORDER, r_row, 1, border_radius=10)
            text(f"{title}: {int(val * 100)}%", r_row.x + 16, r_row.y + 18, WHITE, font_btn)
            bar_x = r_row.x + 350
            pygame.draw.rect(canvas, (22, 42, 40), (bar_x, r_row.y + 24, 300, 12), border_radius=6)
            pygame.draw.rect(canvas, DOOM_GREEN, (bar_x, r_row.y + 24, int(300 * val), 12), border_radius=6)
            r_minus = pygame.Rect(r_row.right - 110, r_row.y + 12, 42, 36)
            r_plus = pygame.Rect(r_row.right - 58, r_row.y + 12, 42, 36)
            draw_button(r_minus, "-", mouse_v, accent=STARK_RED)
            draw_button(r_plus, "+", mouse_v, accent=DOOM_GREEN)
            action_rects[key + "_down"] = r_minus
            action_rects[key + "_up"] = r_plus
            cy += 74

        r_mute = pygame.Rect(panel.x + 30, cy, panel.width - 60, 60)
        draw_button(r_mute, f"MUTE ALL AUDIO: {'MUTED' if settings.get('muted', False) else 'ACTIVE'}", mouse_v,
                    accent=STARK_RED if settings.get("muted", False) else DOOM_GREEN, sublabel="Shortcut: [M]")
        action_rects["mute"] = r_mute

    elif settings_tab == "GAMEPLAY":
        diff = get_diff()
        r_diff = pygame.Rect(panel.x + 30, cy, panel.width - 60, 60)
        draw_button(r_diff, f"DIFFICULTY: {diff['name']}", mouse_v, accent=STARK_GOLD, sublabel=diff["desc"])
        action_rects["difficulty"] = r_diff
        cy += 74

        r_shk = pygame.Rect(panel.x + 30, cy, panel.width - 60, 60)
        draw_button(r_shk, f"SCREEN SHAKE: {'ON' if settings.get('screen_shake', True) else 'OFF'}",
                    mouse_v, accent=DOOM_GREEN, sublabel="Camera feedback on explosions and impacts")
        action_rects["screen_shake"] = r_shk
        cy += 74

        r_prt = pygame.Rect(panel.x + 30, cy, panel.width - 60, 60)
        draw_button(r_prt, f"PARTICLE EFFECTS: {'HIGH' if settings.get('particles', True) else 'MINIMAL'}",
                    mouse_v, accent=DOOM_GREEN, sublabel="Thruster trails, spark bursts, and shockwaves")
        action_rects["particles"] = r_prt

    elif settings_tab == "CONTROLS":
        ctrls = settings.get("controls", DEFAULT_CONTROLS)
        keys_order = list(CONTROL_LABELS.keys())
        for idx, act in enumerate(keys_order):
            col_i = idx % 2
            row_i = idx // 2
            rx = panel.x + 30 + col_i * 405
            ry = cy + row_i * 68
            r_k = pygame.Rect(rx, ry, 395, 58)
            is_reb = (rebinding_action == act)
            kname = "PRESS ANY KEY..." if is_reb else pygame.key.name(ctrls.get(act, DEFAULT_CONTROLS[act])).upper()
            draw_button(r_k, f"{CONTROL_LABELS[act]}", mouse_v,
                        accent=STARK_RED if is_reb else ARC_BLUE, active=is_reb,
                        sublabel=f"Key: [{kname}]  (Click to change)")
            action_rects["rebind_" + act] = r_k

        r_def = pygame.Rect(panel.x + 30, panel.bottom - 54, 260, 40)
        draw_button(r_def, "RESET DEFAULT KEYS", mouse_v, accent=STARK_GOLD)
        action_rects["restore_controls"] = r_def

    back_rect = pygame.Rect(panel.right - 220, panel.bottom - 54, 190, 40)
    draw_button(back_rect, "SAVE & BACK [ESC]", mouse_v, accent=DOOM_GREEN)
    action_rects["back"] = back_rect
    return {"tabs": tab_rects, "actions": action_rects}


def draw_achievements_overlay(mouse_v):
    shade = pygame.Surface((VIRTUAL_W, VIRTUAL_H), pygame.SRCALPHA)
    shade.fill((3, 8, 12, 226))
    canvas.blit(shade, (0, 0))

    panel = pygame.Rect(VIRTUAL_W // 2 - 455, 64, 910, 640)
    pygame.draw.rect(canvas, PANEL, panel, border_radius=18)
    pygame.draw.rect(canvas, STARK_GOLD, panel, 2, border_radius=18)

    text(f"ACHIEVEMENTS ({len(save_data['achievements'])}/{len(ACHIEVEMENTS_DEF)})", panel.x + 28, panel.y + 20, STARK_GOLD, font_title)
    stats_line = f"HIGH SCORE: {save_data['career_score']:06d}   •   TOTAL KILLS: {save_data['total_kills']}   •   BEST COMBO: x{save_data['highest_combo']}   •   CACHES: {save_data['caches_found']}"
    text(stats_line, panel.x + 28, panel.y + 60, ARC_BLUE, font_small)

    for idx, ach in enumerate(ACHIEVEMENTS_DEF):
        col_i = idx % 2
        row_i = idx // 2
        rx = panel.x + 28 + col_i * 432
        ry = panel.y + 92 + row_i * 78
        r = pygame.Rect(rx, ry, 422, 68)
        unlocked = ach["id"] in save_data["achievements"]
        pygame.draw.rect(canvas, (18, 44, 38) if unlocked else (13, 24, 26), r, border_radius=10)
        pygame.draw.rect(canvas, DOOM_GREEN if unlocked else BORDER, r, 2 if unlocked else 1, border_radius=10)
        text(f"{ach['icon']}  {ach['title']}", r.x + 14, r.y + 10, DOOM_GREEN if unlocked else LIGHT_GREY, font_btn, max_w=295)
        text(ach["desc"], r.x + 14, r.y + 38, WHITE if unlocked else MUTED, font_small, max_w=394)
        if unlocked:
            text("UNLOCKED", r.right - 88, r.y + 12, STARK_GOLD, font_tiny)

    back_rect = pygame.Rect(panel.right - 210, panel.bottom - 54, 182, 40)
    draw_button(back_rect, "BACK [ESC]", mouse_v, accent=DOOM_GREEN)
    return {"back": back_rect}


def draw_credits_overlay(mouse_v):
    shade = pygame.Surface((VIRTUAL_W, VIRTUAL_H), pygame.SRCALPHA)
    shade.fill((3, 8, 12, 226))
    canvas.blit(shade, (0, 0))

    panel = pygame.Rect(VIRTUAL_W // 2 - 390, 105, 780, 540)
    pygame.draw.rect(canvas, PANEL, panel, border_radius=18)
    pygame.draw.rect(canvas, DOOM_GREEN, panel, 2, border_radius=18)

    text_center("AVENGERS: DOOMSDAY — MULTIVERSE INTEL", panel.centerx, panel.y + 40, DOOM_GREEN, font_title)
    lines = [
        ("FLIGHT & COMBAT CONTROLS", "WASD / Arrows or Hold Left-Click Mouse Joystick to Fly • SHIFT Boost • SPACE Repulsors • E Missiles • Q Ultimate"),
        ("HOW TO COMPLETE MISSIONS", "Defeat the required Green and Red Doombots shown in the top mission bar."),
        ("OPTIONAL REALITY PERKS", "Fly near orbiting planets to stabilize them for bonus repairs, shards & buffs."),
        ("STARFIGHTER HANGAR", "Spend Vibranium Shards (◈) in the Hangar [B] to upgrade weapons, health & speed."),
        ("DISPLAY & SAVE", f"Press F11 anytime for Fullscreen • Progress auto-saves to {os.path.basename(SAVE_PATH)}"),
    ]
    y = panel.y + 92
    for lbl, val in lines:
        text(lbl, panel.x + 36, y, STARK_GOLD, font_small)
        text(val, panel.x + 36, y + 20, WHITE, font_body, max_w=panel.width - 72)
        y += 72

    back_rect = pygame.Rect(panel.centerx - 105, panel.bottom - 58, 210, 42)
    draw_button(back_rect, "BACK [ESC]", mouse_v, accent=DOOM_GREEN)
    return {"back": back_rect}


def draw_pause_overlay(mouse_v):
    shade = pygame.Surface((VIRTUAL_W, VIRTUAL_H), pygame.SRCALPHA)
    shade.fill((2, 6, 9, 205))
    canvas.blit(shade, (0, 0))

    panel = pygame.Rect(VIRTUAL_W // 2 - 265, 155, 530, 450)
    pygame.draw.rect(canvas, PANEL, panel, border_radius=18)
    pygame.draw.rect(canvas, DOOM_GREEN, panel, 2, border_radius=18)

    text_center("GAME PAUSED", panel.centerx, panel.y + 42, DOOM_GREEN, font_title)
    text_center(f"{missions[mission_i]['title']} • Health {int(hull)}/{int(max_hull)}", panel.centerx, panel.y + 78, LIGHT_GREY, font_body)

    btns = [
        ("resume",   "RESUME MISSION [ESC]",        DOOM_GREEN),
        ("hangar",   "STARFIGHTER HANGAR [B]",      STARK_GOLD),
        ("settings", "SETTINGS & CONTROLS",         ARC_BLUE),
        ("restart",  "RESTART MISSION",             STARK_GOLD),
        ("menu",     "RETURN TO MAIN MENU",         STARK_RED),
    ]
    rects = {}
    y = panel.y + 114
    for key, lbl, acc in btns:
        r = pygame.Rect(panel.x + 42, y, panel.width - 84, 50)
        draw_button(r, lbl, mouse_v, accent=acc)
        rects[key] = r
        y += 60
    return rects


def draw_confirm_dialog(mouse_v, title, subtitle):
    shade = pygame.Surface((VIRTUAL_W, VIRTUAL_H), pygame.SRCALPHA)
    shade.fill((0, 0, 0, 215))
    canvas.blit(shade, (0, 0))

    box = pygame.Rect(VIRTUAL_W // 2 - 260, VIRTUAL_H // 2 - 115, 520, 230)
    pygame.draw.rect(canvas, PANEL, box, border_radius=16)
    pygame.draw.rect(canvas, STARK_RED, box, 2, border_radius=16)
    text_center(title, box.centerx, box.y + 46, STARK_GOLD, font_title)
    text_center(subtitle, box.centerx, box.y + 92, LIGHT_GREY, font_body, max_w=box.width - 40)

    yes_r = pygame.Rect(box.x + 44, box.bottom - 66, 195, 44)
    no_r = pygame.Rect(box.right - 239, box.bottom - 66, 195, 44)
    draw_button(yes_r, "CONFIRM", mouse_v, accent=STARK_RED)
    draw_button(no_r, "CANCEL", mouse_v, accent=DOOM_GREEN)
    return {"yes": yes_r, "no": no_r}


def draw_mission_complete_overlay(mouse_v):
    shade = pygame.Surface((VIRTUAL_W, VIRTUAL_H), pygame.SRCALPHA)
    shade.fill((3, 8, 12, 220))
    canvas.blit(shade, (0, 0))

    sum_data = last_mission_summary or {}
    box = pygame.Rect(VIRTUAL_W // 2 - 360, VIRTUAL_H // 2 - 245, 720, 490)
    pygame.draw.rect(canvas, PANEL, box, border_radius=18)
    pygame.draw.rect(canvas, DOOM_GREEN, box, 2, border_radius=18)

    text_center("MISSION COMPLETED!", box.centerx, box.y + 40, DOOM_GREEN, font_hero)
    text_center(sum_data.get("mission_title", missions[mission_i]["title"]), box.centerx, box.y + 80, STARK_GOLD, font_h2)
    pygame.draw.line(canvas, BORDER, (box.x + 36, box.y + 104), (box.right - 36, box.y + 104))

    bonus_ok = sum_data.get("bonus_achieved", False)
    rows = [
        ("COMPLETED OBJECTIVES", sum_data.get("completed_summary", "All Mission Objectives Fulfilled"), DOOM_GREEN),
        ("SCORE & RANK", f"{sum_data.get('score_earned', score):06d} (+{sum_data.get('mission_bonus_score', 500)} Clear Bonus)  •  RANK {sum_data.get('rank', 'A')}", STARK_GOLD),
        ("SHARD REWARDS", f"+{sum_data.get('base_shards', 50)} Vibranium Shards ◈" + (f"  (+{sum_data.get('bonus_shards', 35)} ◈ Bonus)" if bonus_ok else ""), ARC_BLUE),
        ("NEXT MISSION UNLOCKED", sum_data.get("next_title", "Next Mission Ready"), STARK_GOLD),
    ]

    ry = box.y + 122
    for lbl, val, col in rows:
        text(lbl, box.x + 42, ry, MUTED, font_tiny)
        text(val, box.x + 42, ry + 18, col, font_body, max_w=box.width - 84)
        ry += 62

    r_next = pygame.Rect(box.x + 42, box.bottom - 68, 295, 48)
    r_hangar = pygame.Rect(box.x + 352, box.bottom - 68, 170, 48)
    r_menu = pygame.Rect(box.right - 184, box.bottom - 68, 142, 48)

    draw_button(r_next, "CONTINUE", mouse_v, accent=DOOM_GREEN)
    draw_button(r_hangar, "HANGAR [B]", mouse_v, accent=STARK_GOLD)
    draw_button(r_menu, "MAIN MENU", mouse_v, accent=ARC_BLUE)
    return {"next": r_next, "hangar": r_hangar, "menu": r_menu}


def draw_ending_overlay(mouse_v):
    shade = pygame.Surface((VIRTUAL_W, VIRTUAL_H), pygame.SRCALPHA)
    shade.fill((3, 8, 12, 224))
    canvas.blit(shade, (0, 0))

    box = pygame.Rect(VIRTUAL_W // 2 - 340, VIRTUAL_H // 2 - 225, 680, 450)
    is_destroyed = (game_state == "DESTROYED")
    accent = STARK_RED if is_destroyed else DOOM_GREEN

    pygame.draw.rect(canvas, PANEL, box, border_radius=18)
    pygame.draw.rect(canvas, accent, box, 2, border_radius=18)

    if is_destroyed:
        text_center("STARFIGHTER DESTROYED", box.centerx, box.y + 42, STARK_RED, font_hero)
        text_center("Health Integrity reached zero — Battleworld claims the sector.", box.centerx, box.y + 82, LIGHT_GREY, font_body)
    else:
        text_center("GAME COMPLETED!", box.centerx, box.y + 42, DOOM_GREEN, font_hero)
        text_center("All 5 Avengers: Doomsday missions cleared — Multiverse saved!", box.centerx, box.y + 82, STARK_GOLD, font_h2)

    pygame.draw.line(canvas, BORDER, (box.x + 36, box.y + 108), (box.right - 36, box.y + 108))

    sc = SHIP_CLASSES[ship_class_idx]
    summary = [
        ("STARFIGHTER", sc["name"], STARK_GOLD),
        ("MISSION", f"{missions[mission_i]['title']}", WHITE),
        ("GREEN / RED ENEMIES DEFEATED", f"{mission_green_kills} Green  •  {mission_red_kills} Red", DOOM_GREEN),
        ("TOTAL DOOMBOTS DEFEATED", f"{mission_kills} (Career: {save_data['total_kills']})", ARC_BLUE),
        ("VIBRANIUM SHARDS", f"{shards} ◈", ARC_BLUE),
        ("FINAL SCORE", f"{score:06d} (Best: {save_data['career_score']:06d})", STARK_GOLD),
    ]
    sy = box.y + 124
    for label, val, col in summary:
        text(label, box.x + 48, sy, LIGHT_GREY, font_small)
        v_surf = font_btn.render(val, True, col)
        canvas.blit(v_surf, (box.right - 48 - v_surf.get_width(), sy - 2))
        sy += 38

    r_retry = pygame.Rect(box.x + 44, box.bottom - 64, 195, 44)
    r_hangar = pygame.Rect(box.x + 252, box.bottom - 64, 176, 44)
    r_menu = pygame.Rect(box.right - 224, box.bottom - 64, 180, 44)
    draw_button(r_retry, "REPLAY [R]", mouse_v, accent=DOOM_GREEN)
    draw_button(r_hangar, "HANGAR [B]", mouse_v, accent=STARK_GOLD)
    draw_button(r_menu, "MAIN MENU", mouse_v, accent=ARC_BLUE)
    return {"retry": r_retry, "hangar": r_hangar, "menu": r_menu}


# =====================================================================
# COMPACT PLANET INFO ICON & POPOVER DRAWER
# =====================================================================
def draw_planet_info_widget(mouse_v):
    icon_rect = pygame.Rect(area.right - 46, area.top + 14, 34, 34)
    hovered = icon_rect.collidepoint(mouse_v)
    pygame.draw.rect(canvas, (18, 44, 42) if (hovered or planet_drawer_open) else (10, 24, 24), icon_rect, border_radius=17)
    pygame.draw.rect(canvas, STARK_GOLD if (hovered or planet_drawer_open) else ARC_BLUE, icon_rect, 2, border_radius=17)
    text_center("i", icon_rect.centerx, icon_rect.centery, WHITE, font_btn)

    close_rect = None
    drawer_rect = None
    if planet_drawer_open:
        p = planets[selected]
        drawer_rect = pygame.Rect(area.right - 340, area.top + 56, 328, 330)
        pygame.draw.rect(canvas, PANEL, drawer_rect, border_radius=14)
        pygame.draw.rect(canvas, STARK_GOLD, drawer_rect, 2, border_radius=14)

        close_rect = pygame.Rect(drawer_rect.right - 34, drawer_rect.y + 10, 24, 24)
        pygame.draw.rect(canvas, (36, 20, 24), close_rect, border_radius=6)
        text_center("×", close_rect.centerx, close_rect.centery, STARK_RED, font_btn)

        pygame.draw.circle(canvas, tuple(p["color"]), (drawer_rect.x + 30, drawer_rect.y + 32), 16)
        pygame.draw.circle(canvas, DOOM_GREEN if secured_worlds[selected] else STARK_GOLD, (drawer_rect.x + 30, drawer_rect.y + 32), 19, 2)

        text(p["name"], drawer_rect.x + 56, drawer_rect.y + 14, WHITE, font_h2, max_w=220)
        status_lbl = "STABILIZED" if secured_worlds[selected] else "ACTIVE"
        text(status_lbl, drawer_rect.x + 56, drawer_rect.y + 39, DOOM_GREEN if secured_worlds[selected] else STARK_GOLD, font_tiny)

        pygame.draw.line(canvas, BORDER, (drawer_rect.x + 14, drawer_rect.y + 60), (drawer_rect.right - 14, drawer_rect.y + 60))

        fields = [
            ("SECTOR", p["distance"], WHITE),
            ("GUARDIAN", p["diameter"], ARC_BLUE),
            ("PERK", p.get("perk", "+25 Shards"), DOOM_GREEN),
            ("DANGER LEVEL", p["day"], STARK_GOLD),
        ]
        fy = drawer_rect.y + 70
        for lbl, val, col in fields:
            text(lbl, drawer_rect.x + 16, fy, MUTED, font_tiny)
            text(val, drawer_rect.x + 16, fy + 14, col, font_small, max_w=296)
            fy += 42

        words = p["fact"].split()
        line, yy = "", fy + 4
        for w in words:
            cand = (line + " " + w).strip()
            if font_small.size(cand)[0] > 296:
                text(line, drawer_rect.x + 16, yy, LIGHT_GREY, font_small)
                yy += 16
                line = w
            else:
                line = cand
        if line and yy < drawer_rect.bottom - 14:
            text(line, drawer_rect.x + 16, yy, LIGHT_GREY, font_small)

    return icon_rect, close_rect, drawer_rect


# =====================================================================
# MAIN GAME LOOP
# =====================================================================
def run_frame(dt, events, keys_state, mouse_pos_raw):
    global sim_time, shake_timer, hitstop_timer, game_state, overlay_screen, prev_overlay
    global settings_tab, rebinding_action, ship_class_idx, mission_i, selected
    global fire_cd, missile_cd, ult_cd, invuln_timer, hull, max_hull, shield_hp
    global ship, heading, velocity, score, shards, level_found, total_found, mission_kills
    global combo, combo_timer, combo_announce_timer, mission_elapsed, event_timer
    global overdrive_timer, magnet_timer, quantum_speed_timer, time_freeze_timer, double_reward_timer
    global boss, enemy_spawn_timer, speed, zoom, planet_drawer_open, campaign_intro_timer
    global hangar_feedback_timer

    sim_time += dt
    if shake_timer > 0:
        shake_timer = max(0.0, shake_timer - dt)
    if hitstop_timer > 0:
        hitstop_timer = max(0.0, hitstop_timer - dt)
        dt *= 0.25
    if hangar_feedback_timer > 0:
        hangar_feedback_timer = max(0.0, hangar_feedback_timer - dt)

    mouse_v = screen_to_virtual(*mouse_pos_raw)
    ctrls = settings.get("controls", DEFAULT_CONTROLS)

    for ap in achievement_popups[:]:
        ap["timer"] -= dt
        if ap["timer"] <= 0:
            achievement_popups.remove(ap)

    ui_rects = {}

    # -----------------------------------------------------------------
    # RENDER FULL-SCREEN SPACE BACKGROUND & COMPACT TOP HUD BAR
    # -----------------------------------------------------------------
    shake_ox = random.randint(-4, 4) if (shake_timer > 0 and game_state == "PLAYING" and overlay_screen is None) else 0
    shake_oy = random.randint(-4, 4) if (shake_timer > 0 and game_state == "PLAYING" and overlay_screen is None) else 0

    active_gameplay = (game_state == "PLAYING" and overlay_screen is None and campaign_intro_timer <= 0)
    draw_level_background(dt, active_gameplay, shake_ox, shake_oy)

    m = missions[mission_i]
    obj_done = check_mission_objective_complete()

    # Slim, High-Clarity Top HUD Strip (No countdown timer!)
    pygame.draw.rect(canvas, (7, 17, 18), (10, 8, VIRTUAL_W - 20, HUD_TOP_H - 8), border_radius=10)
    pygame.draw.rect(canvas, BORDER, (10, 8, VIRTUAL_W - 20, HUD_TOP_H - 8), 1, border_radius=10)

    # 1. Health Integrity Bar (Only limited survival resource)
    hull_ratio = max(0.0, min(1.0, hull / max(1.0, max_hull)))
    hull_col = DOOM_GREEN if hull_ratio > 0.35 else STARK_RED
    text("HEALTH", 20, 21, WHITE, font_tiny)
    pygame.draw.rect(canvas, (22, 38, 36), (72, 20, 154, 18), border_radius=6)
    pygame.draw.rect(canvas, hull_col, (72, 20, int(154 * hull_ratio), 18), border_radius=6)
    pygame.draw.rect(canvas, BORDER, (72, 20, 154, 18), 1, border_radius=6)
    text_center(f"{int(hull)}/{int(max_hull)}", 149, 29, WHITE, font_tiny)

    # 2. Clear Mission Objective & Separate Color Enemy Counters
    pygame.draw.line(canvas, BORDER, (240, 14), (240, 46))
    text(f"MISSION {mission_i + 1}/{len(missions)}:", 254, 13, STARK_GOLD, font_tiny)
    text(m["objective_short"], 254, 29, WHITE, font_small, max_w=385)

    # Explicit Progress Counter Badge
    prog_box = pygame.Rect(652, 13, 286, 34)
    pygame.draw.rect(canvas, (14, 34, 30) if obj_done else (12, 26, 28), prog_box, border_radius=8)
    pygame.draw.rect(canvas, DOOM_GREEN if obj_done else STARK_GOLD, prog_box, 1, border_radius=8)

    g_cur = min(mission_green_kills, m.get("green_target", 0))
    g_req = m.get("green_target", 0)
    r_cur = min(mission_red_kills, m.get("red_target", 0))
    r_req = m.get("red_target", 0)

    if obj_done:
        text_center("OBJECTIVE COMPLETE!", prog_box.centerx, prog_box.centery, DOOM_GREEN, font_tiny)
    elif r_req > 0:
        # Draw separate Green and Red progress clearly inside the badge
        g_str = f"Green Enemies: {g_cur} / {g_req}"
        r_str = f"Red Enemies: {r_cur} / {r_req}"
        text(g_str, prog_box.x + 12, prog_box.y + 10, DOOM_GREEN if g_cur >= g_req else WHITE, font_tiny)
        text(r_str, prog_box.x + 158, prog_box.y + 10, DOOM_GREEN if r_cur >= r_req else STARK_RED, font_tiny)
    else:
        p_str = f"Progress: {g_cur} / {g_req}"
        text_center(p_str, prog_box.centerx, prog_box.centery, DOOM_GREEN if g_cur >= g_req else STARK_GOLD, font_tiny)

    # 3. Score, Combo & Shards
    pygame.draw.line(canvas, BORDER, (950, 14), (950, 46))
    text(f"SCORE {score:06d}" + (f" (x{combo})" if combo > 1 else ""), 964, 21, STARK_GOLD, font_small)
    text(f"SHARDS {shards} ◈", 1146, 21, ARC_BLUE, font_small)

    # 4. Compact Pause / Hangar Quick Buttons
    btn_hangar_hud = pygame.Rect(1245, 15, 50, 30)
    btn_pause_hud = pygame.Rect(1300, 15, 44, 30)
    draw_button(btn_hangar_hud, "[B]", mouse_v, accent=STARK_GOLD)
    draw_button(btn_pause_hud, "||", mouse_v, accent=DOOM_GREEN)
    ui_rects["hud_hangar"] = btn_hangar_hud
    ui_rects["hud_pause"] = btn_pause_hud

    # Spacious Playfield Border (Level 1 exact fill; Levels 2-5 show mission space environment inside)
    if mission_i == 0:
        pygame.draw.rect(canvas, (6, 15, 17), area, border_radius=14)
    pygame.draw.rect(canvas, BORDER, area, 1, border_radius=14)

    # -----------------------------------------------------------------
    # SIMULATION UPDATE
    # -----------------------------------------------------------------
    if game_state == "PLAYING" and overlay_screen is None and campaign_intro_timer > 0:
        campaign_intro_timer = max(0.0, campaign_intro_timer - dt)

    active_gameplay = (game_state == "PLAYING" and overlay_screen is None and campaign_intro_timer <= 0)
    if active_gameplay and joystick_active:
        if pygame.mouse.get_pressed()[0]:
            update_mouse_joystick(mouse_v)
        else:
            deactivate_mouse_joystick()
    elif not active_gameplay and joystick_active:
        deactivate_mouse_joystick()

    thrusting = False
    boosting = False
    sc = SHIP_CLASSES[ship_class_idx]
    tether_lvl_bonus = 1.0 + (upgrades["tether"]["level"] - 1) * 0.18
    tether_mult = sc["tether_mult"] * tether_lvl_bonus

    if active_gameplay:
        mission_elapsed += dt
        fire_cd = max(0.0, fire_cd - dt)
        missile_cd = max(0.0, missile_cd - dt)
        ult_cd = max(0.0, ult_cd - dt)
        invuln_timer = max(0.0, invuln_timer - dt)
        overdrive_timer = max(0.0, overdrive_timer - dt)
        magnet_timer = max(0.0, magnet_timer - dt)
        quantum_speed_timer = max(0.0, quantum_speed_timer - dt)
        time_freeze_timer = max(0.0, time_freeze_timer - dt)
        double_reward_timer = max(0.0, double_reward_timer - dt)
        if combo_announce_timer > 0:
            combo_announce_timer = max(0.0, combo_announce_timer - dt)

        if combo_timer > 0:
            combo_timer -= dt
            if combo_timer <= 0:
                combo = 1

        # Spawn boss in boss-enabled missions once enemy quotas are met
        if m.get("boss") and boss is None and check_enemy_quotas_met() and m.get("mode") != "endgame":
            spawn_doom_boss()

        if m.get("mode") == "endgame" and boss is not None:
            boss["shielded"] = (not check_enemy_quotas_met())

        # Dynamic Mid-Mission Events (Never blocks objective enemies)
        event_timer -= dt
        if event_timer <= 0:
            event_timer = random.uniform(22.0, 30.0)
            ev = random.choice(["surge", "supply"])
            if ev == "surge":
                double_reward_timer = 15.0
                add_floating_text(ship, "2X SCORE & SHARDS SURGE (15s)", DOOM_GREEN)
            else:
                pickups.append({"pos": singularity + pygame.Vector2(random.uniform(-180, 180), random.uniform(-130, 130)), "type": "overdrive", "life": 16.0})

        # Unrestricted Continuous Repulsor Fire
        if keys_state[ctrls["fire"]] and fire_cd <= 0:
            fire_repulsors()

        # Responsive Ship Controls (includes Core Thruster Drive upgrade bonus)
        turn_rate = 225.0 * sc["turn_mult"] * (1.0 + (upgrades["tether"]["level"] - 1) * 0.08)
        if keys_state[ctrls["left"]] or keys_state[pygame.K_LEFT]:
            heading += turn_rate * dt
        if keys_state[ctrls["right"]] or keys_state[pygame.K_RIGHT]:
            heading -= turn_rate * dt

        direction = pygame.Vector2(1, 0).rotate(-heading)
        upg_spd_bonus = 1.0 + (upgrades["tether"]["level"] - 1) * 0.12
        spd_bonus = (1.25 if quantum_speed_timer > 0 else 1.0) * upg_spd_bonus

        if keys_state[ctrls["boost"]]:
            boosting = True
            velocity += direction * 540 * sc["speed_mult"] * spd_bonus * dt
            thrusting = True
            if sc["key"] == "thor":
                for en in enemies:
                    if en["pos"].distance_to(ship) < 64:
                        en["hp"] -= 7.0 * dt
                        en["hit_flash"] = 0.08
        elif keys_state[ctrls["thrust"]] or keys_state[pygame.K_UP]:
            velocity += direction * 340 * sc["speed_mult"] * spd_bonus * dt
            thrusting = True

        # Mouse joystick directly steers the ship in the dragged direction.
        if joystick_active and joystick_vector.length() > 0.08:
            direction = joystick_vector.normalize()
            heading = -math.degrees(math.atan2(direction.y, direction.x))
            thrust_strength = min(1.0, joystick_vector.length())
            velocity += direction * 340 * thrust_strength * sc["speed_mult"] * spd_bonus * dt
            thrusting = True

        if keys_state[ctrls["brake"]] or keys_state[pygame.K_DOWN]:
            velocity -= direction * 220 * dt

        # Singularity Gravity Well
        to_core = singularity - ship
        core_dist = to_core.length()
        if 35 < core_dist < 130:
            velocity += to_core.normalize() * (38.0 * dt)
        elif core_dist <= 30:
            push_out = (ship - singularity)
            velocity = (push_out.normalize() * 230) if push_out.length() > 0 else pygame.Vector2(230, 0)
            damage_rocket(18.0, "CORE RADIATION")

        velocity *= 0.982
        max_spd = (450.0 if boosting else 325.0) * sc["speed_mult"] * spd_bonus
        if velocity.length() > max_spd:
            velocity.scale_to_length(max_spd)
        ship += velocity * dt

        if thrusting and settings.get("particles", True) and len(particles) < MAX_PARTICLES:
            nozzle = ship - direction * 17
            p_vel = -direction * random.uniform(90, 180) + pygame.Vector2(random.uniform(-35, 35), random.uniform(-35, 35))
            particles.append({
                "pos": nozzle,
                "vel": p_vel,
                "color": ARC_BLUE if boosting else STARK_GOLD,
                "life": 0.24,
                "max_life": 0.24,
                "size": 3.0 if boosting else 2.2
            })

        # Screen Wrap across full-screen playfield
        if ship.x < area.left:
            ship.x = area.right
        elif ship.x > area.right:
            ship.x = area.left
        if ship.y < area.top:
            ship.y = area.bottom
        elif ship.y > area.bottom:
            ship.y = area.top

        # Player Repulsor Bolts
        for b in lasers[:]:
            b["pos"] += b["vel"] * dt
            b["life"] -= dt
            if b["life"] <= 0 or not area.collidepoint(b["pos"].x, b["pos"].y):
                if b in lasers:
                    lasers.remove(b)
                continue
            hit_any = False
            for en in enemies[:]:
                rad = 28 if en["elite"] else (24 if en["type"] in ("cruiser", "red_cruiser") else 19)
                if b["pos"].distance_to(en["pos"]) < rad:
                    dmg = b["dmg"]
                    en["hp"] -= dmg
                    en["hit_flash"] = 0.10
                    spawn_explosion(b["pos"], (ARC_BLUE, WHITE), 6, 0.45)
                    hit_any = True

                    if b["style"] in ("lightning", "omega"):
                        for other in enemies:
                            if other is not en and other["pos"].distance_to(en["pos"]) < 120:
                                other["hp"] -= dmg * 0.65
                                other["hit_flash"] = 0.10
                                if other["hp"] <= 0:
                                    handle_enemy_destroyed(other)
                                break

                    if b["bounces"] > 0:
                        b["bounces"] -= 1
                        nxt = next((o for o in enemies if o is not en and o["pos"].distance_to(b["pos"]) < 185), None)
                        if nxt is not None:
                            to_n = nxt["pos"] - b["pos"]
                            if to_n.length() > 0:
                                b["vel"] = to_n.normalize() * b["vel"].length()
                                hit_any = False

                    if en["hp"] <= 0:
                        handle_enemy_destroyed(en)
                    break

            if not hit_any and boss is not None and b["pos"].distance_to(boss["pos"]) < 56:
                if boss.get("shielded"):
                    spawn_explosion(b["pos"], (ARC_BLUE, WHITE), 5, 0.4)
                else:
                    boss_mult = 1.25 if sc["key"] == "omega_prime" else 1.0
                    boss["hp"] -= b["dmg"] * boss_mult
                    boss["hit_flash"] = 0.08
                    spawn_explosion(b["pos"], (ARC_BLUE, STARK_GOLD), 7, 0.5)
                hit_any = True

            if hit_any and not b.get("pierce") and b in lasers:
                lasers.remove(b)

        # Unrestricted Homing Arc-Missiles
        for ms in missiles[:]:
            ms["life"] -= dt
            if ms["life"] <= 0 or not area.collidepoint(ms["pos"].x, ms["pos"].y):
                if ms in missiles:
                    missiles.remove(ms)
                continue
            target_pos = None
            if ms["target"] in enemies:
                target_pos = ms["target"]["pos"]
            elif enemies:
                nearest = min(enemies, key=lambda e_item: e_item["pos"].distance_to(ms["pos"]))
                ms["target"] = nearest
                target_pos = nearest["pos"]
            elif boss is not None:
                target_pos = boss["pos"]

            if target_pos is not None:
                to_t = target_pos - ms["pos"]
                if to_t.length() > 1:
                    desired = to_t.normalize() * 490
                    ms["vel"] = ms["vel"].lerp(desired, min(1.0, 7.6 * dt))
            ms["pos"] += ms["vel"] * dt

            if settings.get("particles", True) and len(particles) < MAX_PARTICLES:
                particles.append({
                    "pos": pygame.Vector2(ms["pos"]),
                    "vel": pygame.Vector2(random.uniform(-20, 20), random.uniform(-20, 20)),
                    "color": STARK_GOLD,
                    "life": 0.22,
                    "max_life": 0.22,
                    "size": 2.4
                })

            hit_m = False
            for en in enemies[:]:
                if ms["pos"].distance_to(en["pos"]) < 26:
                    en["hp"] -= ms["dmg"]
                    en["hit_flash"] = 0.14
                    spawn_explosion(ms["pos"], (STARK_GOLD, STARK_RED, DOOM_GREEN), 22, 1.2)
                    add_shockwave(ms["pos"], STARK_GOLD, 66)
                    play_sfx(SFX_EXPLODE)
                    trigger_shake(0.18)
                    if en["hp"] <= 0:
                        handle_enemy_destroyed(en, method="missile")
                    hit_m = True
                    break
            if not hit_m and boss is not None and ms["pos"].distance_to(boss["pos"]) < 58:
                if not boss.get("shielded"):
                    boss_mult = 1.25 if sc["key"] == "omega_prime" else 1.0
                    boss["hp"] -= ms["dmg"] * 1.4 * boss_mult
                    boss["hit_flash"] = 0.16
                spawn_explosion(ms["pos"], (STARK_GOLD, STARK_RED), 20, 1.1)
                play_sfx(SFX_EXPLODE)
                hit_m = True
            if hit_m and ms in missiles:
                missiles.remove(ms)

        # Continuous Objective-Aware Enemy Spawning (Never starves needed colors!)
        diff = get_diff()
        enemy_spawn_timer -= dt
        max_enemies = m.get("max_enemies", 5)
        spawn_rate = m.get("spawn_rate", 2.2) * diff["spawn_mult"]

        green_needed = max(0, m.get("green_target", 0) - mission_green_kills)
        red_needed = max(0, m.get("red_target", 0) - mission_red_kills)
        active_green = sum(1 for e in enemies if e.get("color_tag") == "green")
        active_red = sum(1 for e in enemies if e.get("color_tag") == "red")

        # If a needed color has 0 active enemies on screen, spawn one promptly
        urgent_need = (green_needed > 0 and active_green == 0) or (red_needed > 0 and active_red == 0)
        if urgent_need and len(enemies) < max_enemies:
            enemy_spawn_timer = min(enemy_spawn_timer, 0.45)

        if enemy_spawn_timer <= 0 and len(enemies) < max_enemies:
            spawn_enemy()
            enemy_spawn_timer = spawn_rate

        for en in enemies[:]:
            if en["hit_flash"] > 0:
                en["hit_flash"] = max(0.0, en["hit_flash"] - dt)
            if time_freeze_timer > 0:
                continue
            en["wobble"] += dt * 2.4
            to_target = ship - en["pos"]
            dist_t = to_target.length()
            if dist_t > 1:
                desired_dir = to_target.normalize()
                perp = pygame.Vector2(-desired_dir.y, desired_dir.x) * math.sin(en["wobble"])
                keep_dist = 165
                move_dir = (desired_dir * 0.70 + perp * 0.70).normalize() if dist_t > keep_dist else perp
                # Gradual slight speed increase per level
                spd = (138 if en.get("color_tag") == "red" else 124) + mission_i * 7
                en["vel"] = en["vel"].lerp(move_dir * spd, min(1.0, 3.0 * dt))
                en["angle"] = math.degrees(math.atan2(-to_target.y, to_target.x))
            en["pos"] += en["vel"] * dt
            en["pos"].x = max(area.left + 24, min(area.right - 24, en["pos"].x))
            en["pos"].y = max(area.top + 24, min(area.bottom - 24, en["pos"].y))

            dist_p = ship.distance_to(en["pos"])
            col_r = 30 if en["elite"] else (26 if en["type"] in ("cruiser", "red_cruiser") else 20)
            if dist_p < col_r and invuln_timer <= 0:
                push = (ship - en["pos"])
                velocity = (push.normalize() * 215) if push.length() > 0 else pygame.Vector2(215, 0)
                en["hp"] -= 2.5
                damage_rocket(14.0, "COLLISION")
                if en["hp"] <= 0:
                    handle_enemy_destroyed(en)
                continue

            en["fire_cd"] -= dt
            if en["fire_cd"] <= 0 and dist_t < 450 and dist_t > 1:
                en["fire_cd"] = max(1.35, random.uniform(2.0, 3.0) - mission_i * 0.12)
                bolt_dir = to_target.normalize()
                spreads = (-13, 0, 13) if (en["type"] in ("cruiser", "red_cruiser", "elite")) else (0,)
                for sp_deg in spreads:
                    bd = bolt_dir.rotate(sp_deg)
                    enemy_bolts.append({
                        "pos": pygame.Vector2(en["pos"]) + bd * 16,
                        "vel": bd * (245 + mission_i * 12),
                        "life": 2.1,
                        "color_tag": en.get("color_tag", "green")
                    })

        # Update Boss (Missions 3-5)
        if boss is not None:
            if boss["hit_flash"] > 0:
                boss["hit_flash"] = max(0.0, boss["hit_flash"] - dt)
            if boss["hp"] <= 0:
                diff = get_diff()
                score += round(2500 * combo * diff["score_mult"])
                shards += 110
                mission_kills += 1
                save_data["total_kills"] += 1
                unlock_achievement("doom_slayer")
                spawn_explosion(boss["pos"], (DOOM_GREEN, STARK_GOLD, ARC_BLUE, WHITE), 65, 1.75)
                add_shockwave(boss["pos"], STARK_GOLD, 240)
                add_floating_text(boss["pos"], f"{boss['name']} DEFEATED! +2500", STARK_GOLD)
                play_sfx(SFX_ULT)
                trigger_shake(0.60)
                boss = None
            elif time_freeze_timer <= 0:
                boss["phase"] += dt * (1.15 if mission_i == 4 else 0.85)
                boss["beam_angle"] += 72.0 * dt
                if mission_i == 4:
                    # God Emperor Doom sweeps across the entire arena, not just the top.
                    phase = boss["phase"]
                    boss["pos"].x = area.centerx + math.sin(phase * 0.72) * (area.width * 0.39)
                    boss["pos"].y = area.centery + math.sin(phase * 1.13 + 1.2) * (area.height * 0.34)
                    boss["pos"].x = max(area.left + 95, min(area.right - 95, boss["pos"].x))
                    boss["pos"].y = max(area.top + 90, min(area.bottom - 90, boss["pos"].y))
                else:
                    boss["pos"].x = singularity.x + math.cos(boss["phase"]) * 280
                    boss["pos"].y = area.top + 105 + math.sin(boss["phase"] * 1.4) * 34
                if ship.distance_to(boss["pos"]) < 56 and invuln_timer <= 0:
                    push = ship - boss["pos"]
                    velocity = (push.normalize() * 245) if push.length() > 0 else pygame.Vector2(0, 245)
                    damage_rocket(20.0, "DREADNOUGHT IMPACT")
                boss["fire_cd"] -= dt
                if boss["fire_cd"] <= 0:
                    if mission_i == 4:
                        # Final boss fires aimed volleys at the player from every position.
                        boss["fire_cd"] = 0.78 if boss["hp"] > boss["max_hp"] * 0.35 else 0.58
                        aim = ship - boss["pos"]
                        if aim.length() < 1:
                            aim = pygame.Vector2(1, 0)
                        aim = aim.normalize()
                        for spread in (-18, -9, 0, 9, 18):
                            bd = aim.rotate(spread)
                            enemy_bolts.append({
                                "pos": boss["pos"] + bd * 48,
                                "vel": bd * 285,
                                "life": 3.0,
                                "color_tag": "red"
                            })
                    else:
                        boss["fire_cd"] = max(1.15, 1.75 - mission_i * 0.1)
                        ways = 10 if boss["hp"] < boss["max_hp"] * 0.5 else 8
                        for k in range(ways):
                            ang = math.radians(boss["beam_angle"] + k * (360 / ways))
                            bd = pygame.Vector2(math.cos(ang), math.sin(ang))
                            enemy_bolts.append({
                                "pos": boss["pos"] + bd * 48,
                                "vel": bd * 230,
                                "life": 2.4,
                                "color_tag": "green"
                            })

        # Enemy Bolts & Near-Miss Graze
        for eb in enemy_bolts[:]:
            eb["pos"] += eb["vel"] * dt
            eb["life"] -= dt
            if eb["life"] <= 0 or not area.collidepoint(eb["pos"].x, eb["pos"].y):
                enemy_bolts.remove(eb)
                continue
            d_ship = eb["pos"].distance_to(ship)
            if d_ship < 17:
                enemy_bolts.remove(eb)
                damage_rocket(12.0, "PLASMA HIT")
            elif boosting and 17 <= d_ship < 34 and not eb.get("grazed"):
                eb["grazed"] = True
                score += 25 * combo
                combo_timer = min(5.0, combo_timer + 0.8)
                add_floating_text(ship, f"GRAZE +{25 * combo}", ARC_BLUE)

        # Pickups + Magnet Pull
        mag_rad = 340.0 if magnet_timer > 0 else (125.0 if sc["key"] == "strange" else 70.0)
        for pk in pickups[:]:
            pk["life"] -= dt
            if pk["life"] <= 0:
                pickups.remove(pk)
                continue
            d_pk = ship.distance_to(pk["pos"])
            if 1 < d_pk < mag_rad:
                pk["pos"] += (ship - pk["pos"]).normalize() * 250 * dt
            if d_pk < 30:
                pt = pk["type"]
                if pt == "repair":
                    hull = min(max_hull, hull + 28.0)
                    shards += 12
                    add_floating_text(pk["pos"], "+28 HEALTH & +12 ◈", ARC_BLUE)
                elif pt == "overdrive":
                    overdrive_timer = max(overdrive_timer, 8.0)
                    add_floating_text(pk["pos"], "WEAPON OVERDRIVE (8s)", STARK_GOLD)
                elif pt == "magnet":
                    magnet_timer = max(magnet_timer, 12.0)
                    add_floating_text(pk["pos"], "SECTOR MAGNET (12s)", DOOM_GREEN)
                else:
                    shield_hp = min(50.0, shield_hp + 25.0)
                    add_floating_text(pk["pos"], "+25 AEGIS SHIELD", ARC_BLUE)
                score += 60 * combo
                add_shockwave(pk["pos"], ARC_BLUE, 44)
                play_sfx(SFX_PICKUP)
                pickups.remove(pk)

        # Immediate Mission Completion once objectives are met
        if check_mission_objective_complete():
            complete_current_mission()

    # Animate Particles, Shockwaves & Floating Texts
    if overlay_screen is None and game_state not in ("INSTRUCTIONS", "MENU", "MISSION_SELECT"):
        for pt in particles[:]:
            pt["pos"] += pt["vel"] * dt
            pt["vel"] *= 0.94
            pt["life"] -= dt
            if pt["life"] <= 0:
                particles.remove(pt)

        for sw in shockwaves[:]:
            sw["life"] -= dt
            prog = 1.0 - (sw["life"] / sw["max_life"])
            sw["r"] = 6.0 + (sw["max_r"] - 6.0) * prog
            if sw["life"] <= 0:
                shockwaves.remove(sw)

        for ft in floating_texts[:]:
            ft["pos"].y -= 28 * dt
            ft["life"] -= dt
            if ft["life"] <= 0:
                floating_texts.remove(ft)

    # -----------------------------------------------------------------
    # RENDER FULL-SCREEN PLAYFIELD CONTENT
    # -----------------------------------------------------------------
    canvas.set_clip(area)
    draw_playfield_haze(shake_ox, shake_oy)

    for p in planets:
        rx = int(p["orbit"] * 0.94 * zoom * 1.25)
        ry = int(p["orbit"] * 0.94 * zoom * 0.88)
        pygame.draw.ellipse(canvas, (26, 66, 56), (int(singularity.x - rx + shake_ox), int(singularity.y - ry + shake_oy), rx * 2, ry * 2), 1)

    # Central Singularity Core
    cx, cy = int(singularity.x + shake_ox), int(singularity.y + shake_oy)
    pulse = int(4 * math.sin(sim_time * 4.0))
    for r, c in [(56 + pulse, (14, 48, 34)), (44, (24, 102, 64)), (33 - pulse // 2, (42, 192, 116)), (22, (165, 255, 205))]:
        pygame.draw.circle(canvas, c, (cx, cy), r)
    pygame.draw.circle(canvas, (8, 22, 18), (cx, cy), 12)
    for k in range(4):
        ang = sim_time * 1.4 + k * (math.pi / 2)
        p1 = (cx + int(math.cos(ang) * 16), cy + int(math.sin(ang) * 16))
        p2 = (cx + int(math.cos(ang) * 46), cy + int(math.sin(ang) * 46))
        pygame.draw.line(canvas, DOOM_GREEN, p1, p2, 2)
    text("DOOM CORE", cx - 34, cy + 44, DOOM_GREEN, font_small)

    # Orbiting Realities (Optional Bonus Perks)
    for i, p in enumerate(planets):
        if active_gameplay:
            angles[i] = (angles[i] + p["orbit_speed"] * speed * dt) % math.tau
        px, py = world_pos(i)
        px += shake_ox
        py += shake_oy
        r = max(6, int(p["size"] * zoom))
        col = tuple(p["color"])

        dist = ship.distance_to((px, py))
        if active_gameplay and not secured_worlds[i] and dist < r + 72:
            world_charge[i] = min(1.0, world_charge[i] + dt * 1.15 * tether_mult)
            mid = (ship + pygame.Vector2(px, py)) * 0.5 + pygame.Vector2(random.uniform(-6, 6), random.uniform(-6, 6))
            pygame.draw.line(canvas, DOOM_GREEN, (int(ship.x), int(ship.y)), (int(mid.x), int(mid.y)), 2)
            pygame.draw.line(canvas, STARK_GOLD, (int(mid.x), int(mid.y)), (int(px), int(py)), 2)
            if world_charge[i] >= 1.0:
                secured_worlds[i] = True
                level_found += 1
                total_found += 1
                rew_mult = 2 if double_reward_timer > 0 else 1
                pts = 220 * combo * rew_mult
                shd = 25 * rew_mult
                score += pts
                shards += shd
                selected = i
                increment_combo(1)
                if all(secured_worlds):
                    unlock_achievement("all_realities")
                add_shockwave((px, py), DOOM_GREEN, 72)
                spawn_explosion((px, py), (DOOM_GREEN, STARK_GOLD, WHITE), 18, 0.85)
                add_floating_text((px, py - 15), f"+{pts} {p['name'].upper()} PERK (+{shd} ◈)", DOOM_GREEN)
                play_sfx(SFX_STABILIZE)
                apply_reality_perk(p["name"])
        elif not secured_worlds[i] and world_charge[i] > 0:
            world_charge[i] = max(0.0, world_charge[i] - dt * 0.35)

        pygame.draw.circle(canvas, tuple(int(c * 0.42) for c in col), (int(px) + 2, int(py) + 3), r + 1)
        pygame.draw.circle(canvas, col, (int(px), int(py)), r)
        pygame.draw.circle(canvas, tuple(min(255, c + 45) for c in col), (int(px) - r // 3, int(py) - r // 3), max(2, r // 3))

        if p["name"] == "Earth-928":
            pygame.draw.ellipse(canvas, STARK_GOLD, (int(px) - r - 12, int(py) - 5, r * 2 + 24, 10), 2)
            pygame.draw.circle(canvas, col, (int(px), int(py)), r)

        if not secured_worlds[i] and world_charge[i] > 0:
            arc_rect = pygame.Rect(int(px - r - 9), int(py - r - 9), (r + 9) * 2, (r + 9) * 2)
            pygame.draw.arc(canvas, STARK_GOLD, arc_rect, 0, world_charge[i] * math.tau, 3)

        if secured_worlds[i]:
            pygame.draw.circle(canvas, DOOM_GREEN, (int(px), int(py)), r + 5, 1)
        if i == selected:
            pygame.draw.circle(canvas, STARK_GOLD, (int(px), int(py)), r + 8, 2)
        if settings.get("labels", True):
            text(p["name"], px + r + 9, py - 8, DOOM_GREEN if secured_worlds[i] else WHITE, font_small)

    # Hidden Anomaly Caches
    for hc in hidden_caches:
        if hc["collected"]:
            continue
        hx = hc["pos"].x + shake_ox
        hy = hc["pos"].y + shake_oy
        d_hc = ship.distance_to(hc["pos"])
        if d_hc < 155:
            hc["revealed"] = True
        if hc["revealed"]:
            pulse_r = 10 + int(3 * math.sin(sim_time * 5.0))
            pygame.draw.circle(canvas, VOID_PURPLE, (int(hx), int(hy)), pulse_r, 2)
            pygame.draw.circle(canvas, STARK_GOLD, (int(hx), int(hy)), 4)
            text("CACHE", hx + 12, hy - 7, VOID_PURPLE, font_tiny)
        else:
            if int(sim_time * 3) % 2 == 0:
                pygame.draw.circle(canvas, (70, 55, 110), (int(hx), int(hy)), 3)

        if active_gameplay and d_hc < 34:
            hc["collected"] = True
            shards += hc["shards"]
            score += 350 * combo
            save_data["caches_found"] += 1
            check_progression_unlocks()
            add_shockwave((hx, hy), VOID_PURPLE, 75)
            add_floating_text((hx, hy), f"{hc['label']} +{hc['shards']} ◈", VOID_PURPLE)
            play_sfx(SFX_ACHIEVE)

    # Optional Bonus Rifts & Beacons
    for obj in objects:
        if obj["found"]:
            continue
        ox = obj["pos"].x + shake_ox
        oy = obj["pos"].y + shake_oy
        r = obj["radius"]
        c = obj["color"]

        if active_gameplay and ship.distance_to(obj["pos"]) < r + 70:
            obj["charge"] = min(1.0, obj["charge"] + dt * 1.25 * tether_mult)
            mid = (ship + pygame.Vector2(ox, oy)) * 0.5 + pygame.Vector2(random.uniform(-5, 5), random.uniform(-5, 5))
            pygame.draw.line(canvas, ARC_BLUE, (int(ship.x), int(ship.y)), (int(mid.x), int(mid.y)), 2)
            pygame.draw.line(canvas, STARK_GOLD, (int(mid.x), int(mid.y)), (int(ox), int(oy)), 2)
            if obj["charge"] >= 1.0:
                obj["found"] = True
                level_found += 1
                total_found += 1
                rew_mult = 2 if double_reward_timer > 0 else 1
                pts = 140 * combo * rew_mult
                shd = 16 * rew_mult
                score += pts
                shards += shd
                increment_combo(1)
                add_shockwave((ox, oy), ARC_BLUE, 58)
                spawn_explosion((ox, oy), (ARC_BLUE, STARK_GOLD, WHITE), 16, 0.8)
                add_floating_text((ox, oy - 14), f"+{pts} {obj['name'].upper()} (+{shd} ◈)", ARC_BLUE)
                play_sfx(SFX_STABILIZE)
                continue
        elif obj["charge"] > 0:
            obj["charge"] = max(0.0, obj["charge"] - dt * 0.35)

        pygame.draw.circle(canvas, tuple(int(v * 0.45) for v in c), (int(ox) + 3, int(oy) + 4), r + 2)
        pygame.draw.circle(canvas, c, (int(ox), int(oy)), r)
        pygame.draw.circle(canvas, tuple(min(255, v + 45) for v in c), (int(ox) - 4, int(oy) - 5), max(3, r // 4))

        rot_ang = sim_time * 1.8
        d_pts = [
            (int(ox + math.cos(rot_ang + k * math.pi / 2) * (r + 8)),
             int(oy + math.sin(rot_ang + k * math.pi / 2) * (r + 8)))
            for k in range(4)
        ]
        pygame.draw.polygon(canvas, STARK_GOLD, d_pts, 1)

        if obj["charge"] > 0:
            arc_rect = pygame.Rect(int(ox - r - 9), int(oy - r - 9), (r + 9) * 2, (r + 9) * 2)
            pygame.draw.arc(canvas, ARC_BLUE, arc_rect, 0, obj["charge"] * math.tau, 3)

        if settings.get("labels", True):
            text(obj["name"], ox + r + 10, oy - 8, LIGHT_GREY, font_small)

    # Pickups
    p_cols = {"repair": ARC_BLUE, "overdrive": STARK_GOLD, "magnet": DOOM_GREEN, "shield": VOID_PURPLE}
    p_tags = {"repair": "+HP", "overdrive": "OVR", "magnet": "MAG", "shield": "SHD"}
    for pk in pickups:
        if pk["life"] < 2.5 and int(sim_time * 10) % 2 == 0:
            continue
        px, py = int(pk["pos"].x + shake_ox), int(pk["pos"].y + shake_oy)
        pc = p_cols.get(pk["type"], ARC_BLUE)
        pygame.draw.circle(canvas, pc, (px, py), 10, 2)
        text(p_tags.get(pk["type"], "+"), px - 10, py - 6, WHITE, font_tiny)

    # Lasers, Missiles, Enemy Bolts
    for b in lasers:
        p1 = b["pos"]
        vel_len = b["vel"].length()
        dir_u = (b["vel"] / vel_len) if vel_len > 0 else pygame.Vector2(1, 0)
        p2 = p1 - dir_u * (24 if b["style"] == "rt_beam" else 14)
        col_l = STARK_GOLD if b["style"] == "rt_beam" else (DOOM_GREEN if b["style"] == "eldritch" else (VOID_PURPLE if b["style"] == "omega" else ARC_BLUE))
        w_l = 5 if b["style"] == "rt_beam" else 3
        pygame.draw.line(canvas, col_l, (int(p1.x), int(p1.y)), (int(p2.x), int(p2.y)), w_l)
        pygame.draw.line(canvas, WHITE, (int(p1.x), int(p1.y)), (int(p2.x), int(p2.y)), 1)

    for ms in missiles:
        pygame.draw.circle(canvas, STARK_GOLD, (int(ms["pos"].x), int(ms["pos"].y)), 4)
        pygame.draw.circle(canvas, STARK_RED, (int(ms["pos"].x), int(ms["pos"].y)), 7, 1)

    for eb in enemy_bolts:
        bolt_col = STARK_RED if eb.get("color_tag") == "red" else DOOM_GREEN
        pygame.draw.circle(canvas, bolt_col, (int(eb["pos"].x), int(eb["pos"].y)), 4)
        pygame.draw.circle(canvas, WHITE, (int(eb["pos"].x), int(eb["pos"].y)), 2)

    for en in enemies:
        draw_doombot(en)

    draw_doom_boss()

    for sw in shockwaves:
        pygame.draw.circle(canvas, sw["color"], (int(sw["pos"].x), int(sw["pos"].y)), int(sw["r"]), 2)

    for pt in particles:
        alpha_scale = max(0.2, pt["life"] / pt["max_life"])
        pygame.draw.circle(canvas, pt["color"], (int(pt["pos"].x), int(pt["pos"].y)), max(1, int(pt["size"] * alpha_scale)))

    draw_starfighter_rocket((ship.x + shake_ox, ship.y + shake_oy), heading, thrusting, boosting)
    if game_state == "PLAYING" and overlay_screen is None and campaign_intro_timer <= 0:
        draw_mouse_joystick()

    for ft in floating_texts:
        text(ft["msg"], ft["pos"].x - 55, ft["pos"].y, ft["color"], font_tiny)

    # -----------------------------------------------------------------
    # CLEAN IN-GAME INDICATORS & COMPACT PLANET INFO ICON
    # -----------------------------------------------------------------
    if game_state == "PLAYING":
        if combo_announce_timer > 0 and combo_announce:
            text_center(combo_announce, area.centerx, area.top + 86, STARK_GOLD, font_title)

        p_icon_r, p_close_r, p_drawer_r = draw_planet_info_widget(mouse_v)
        ui_rects["planet_icon"] = p_icon_r
        ui_rects["planet_close"] = p_close_r
        ui_rects["planet_drawer"] = p_drawer_r

        if campaign_intro_timer > 0:
            intro_shade = pygame.Surface((area.width, area.height), pygame.SRCALPHA)
            intro_shade.fill((3, 9, 13, 195))
            canvas.blit(intro_shade, area.topleft)

            ibox = pygame.Rect(area.centerx - 330, area.centery - 155, 660, 310)
            pygame.draw.rect(canvas, PANEL, ibox, border_radius=18)
            pygame.draw.rect(canvas, DOOM_GREEN, ibox, 2, border_radius=18)

            text_center("AVENGERS: DOOMSDAY — FLIGHT BRIEF", ibox.centerx, ibox.y + 40, DOOM_GREEN, font_title)
            text_center(f"PRIMARY OBJECTIVE: {m['objective_short']}", ibox.centerx, ibox.y + 84, STARK_GOLD, font_h2)
            text_center(m["how_to"], ibox.centerx, ibox.y + 116, WHITE, font_body)

            pygame.draw.line(canvas, BORDER, (ibox.x + 40, ibox.y + 144), (ibox.right - 40, ibox.y + 144))
            text_center("CONTROLS", ibox.centerx, ibox.y + 168, ARC_BLUE, font_btn)
            text_center("WASD / Arrows or Hold Left-Click Mouse Joystick: Fly   •   SHIFT: Boost   •   SPACE: Repulsors   •   E: Missiles   •   Q: Ultimate", ibox.centerx, ibox.y + 198, WHITE, font_small, max_w=ibox.width - 40)
            text_center("B: Starfighter Hangar   •   ESC: Pause   •   F11: Fullscreen", ibox.centerx, ibox.y + 224, LIGHT_GREY, font_small)
            text_center(f"Launching in {math.ceil(campaign_intro_timer)}...", ibox.centerx, ibox.bottom - 32, DOOM_GREEN, font_btn)

    canvas.set_clip(None)

    # -----------------------------------------------------------------
    # FULLSCREEN / MODAL OVERLAYS
    # -----------------------------------------------------------------
    if game_state == "INSTRUCTIONS" and overlay_screen is None:
        draw_instructions_screen()
    elif game_state == "MENU" and overlay_screen is None:
        ui_rects["menu"] = draw_main_menu(mouse_v)
    elif game_state == "MISSION_SELECT" and overlay_screen is None:
        ui_rects["mselect"] = draw_mission_select(mouse_v)
    elif game_state == "MISSION_COMPLETE" and overlay_screen is None:
        ui_rects["mcomplete"] = draw_mission_complete_overlay(mouse_v)
    elif game_state in ("DESTROYED", "VICTORY") and overlay_screen is None:
        ui_rects["ending"] = draw_ending_overlay(mouse_v)
    elif overlay_screen == "HANGAR":
        ui_rects["hangar"] = draw_hangar_overlay(mouse_v)
    elif overlay_screen == "SETTINGS":
        ui_rects["settings"] = draw_settings_overlay(mouse_v)
    elif overlay_screen == "ACHIEVEMENTS":
        ui_rects["achievements"] = draw_achievements_overlay(mouse_v)
    elif overlay_screen == "CREDITS":
        ui_rects["credits"] = draw_credits_overlay(mouse_v)
    elif overlay_screen == "PAUSE":
        ui_rects["pause"] = draw_pause_overlay(mouse_v)
    elif overlay_screen == "CONFIRM_QUIT":
        ui_rects["confirm"] = draw_confirm_dialog(mouse_v, "QUIT GAME?", "Your progress and settings are saved automatically.")
    elif overlay_screen == "CONFIRM_MENU":
        ui_rects["confirm"] = draw_confirm_dialog(mouse_v, "RETURN TO MAIN MENU?", "Current mission progress will be lost, career stats are saved.")
    elif overlay_screen == "CONFIRM_RESTART":
        ui_rects["confirm"] = draw_confirm_dialog(mouse_v, "RESTART MISSION?", "Restart the current mission from the beginning?")
    elif overlay_screen == "CONFIRM_NEW_GAME":
        ui_rects["confirm"] = draw_confirm_dialog(mouse_v, "START NEW GAME?", "Existing mission progress and career stats will reset. Settings are kept.")

    # Achievement Slide-In Notification Popup
    if achievement_popups:
        ap = achievement_popups[0]
        pop = pygame.Rect(VIRTUAL_W - 380, 68, 360, 64)
        pygame.draw.rect(canvas, (14, 38, 32), pop, border_radius=12)
        pygame.draw.rect(canvas, STARK_GOLD, pop, 2, border_radius=12)
        text("★ ACHIEVEMENT UNLOCKED!", pop.x + 14, pop.y + 8, STARK_GOLD, font_tiny)
        text(ap["title"], pop.x + 14, pop.y + 23, DOOM_GREEN, font_btn)
        text(ap["desc"], pop.x + 14, pop.y + 44, WHITE, font_tiny)

    # -----------------------------------------------------------------
    # PROCESS INPUT EVENTS
    # -----------------------------------------------------------------
    keep_running = True
    for e in events:
        if e.type == pygame.QUIT:
            sync_save_progress()
            keep_running = False
        elif e.type == pygame.VIDEORESIZE:
            recompute_viewport()
        elif e.type == pygame.WINDOWFOCUSLOST:
            if game_state == "PLAYING" and overlay_screen is None and campaign_intro_timer <= 0:
                overlay_screen = "PAUSE"
        elif e.type == pygame.KEYDOWN:
            if game_state == "INSTRUCTIONS" and overlay_screen is None:
                if e.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                    play_sfx(SFX_CLICK)
                    game_state = "MENU"
                continue

            if overlay_screen == "SETTINGS" and settings_tab == "CONTROLS" and rebinding_action is not None:
                if e.key != pygame.K_ESCAPE:
                    settings["controls"][rebinding_action] = e.key
                    write_save_data(save_data)
                    play_sfx(SFX_PICKUP)
                rebinding_action = None
                continue

            if e.key == pygame.K_F11:
                modes = ["windowed", "borderless", "fullscreen"]
                cur = settings.get("display_mode", "windowed")
                settings["display_mode"] = modes[(modes.index(cur) + 1) % len(modes)]
                apply_display_mode()
                write_save_data(save_data)
                continue

            if e.key == pygame.K_m and rebinding_action is None:
                settings["muted"] = not settings.get("muted", False)
                apply_audio_volumes()
                write_save_data(save_data)

            if e.key == pygame.K_ESCAPE:
                play_sfx(SFX_CLICK)
                if overlay_screen in ("CONFIRM_QUIT", "CONFIRM_MENU", "CONFIRM_RESTART", "CONFIRM_NEW_GAME"):
                    overlay_screen = prev_overlay
                elif overlay_screen in ("HANGAR", "SETTINGS", "ACHIEVEMENTS", "CREDITS"):
                    overlay_screen = prev_overlay
                    prev_overlay = None
                elif overlay_screen == "PAUSE":
                    overlay_screen = None
                elif planet_drawer_open:
                    planet_drawer_open = False
                elif game_state == "PLAYING":
                    overlay_screen = "PAUSE"
                elif game_state == "MISSION_SELECT":
                    game_state = "MENU"
                elif game_state in ("DESTROYED", "VICTORY", "MISSION_COMPLETE"):
                    game_state = "MENU"
                elif game_state == "MENU":
                    prev_overlay = None
                    overlay_screen = "CONFIRM_QUIT"
                continue

            if game_state == "PLAYING" and overlay_screen is None:
                if campaign_intro_timer > 0 and e.key in (pygame.K_SPACE, pygame.K_RETURN):
                    campaign_intro_timer = 0.0
                    continue
                if e.key == pygame.K_p:
                    overlay_screen = "PAUSE"
                elif e.key == pygame.K_i:
                    planet_drawer_open = not planet_drawer_open
                    play_sfx(SFX_CLICK)
                elif e.key == ctrls["hangar"]:
                    prev_overlay = None
                    overlay_screen = "HANGAR"
                elif e.key == ctrls["fire"] and campaign_intro_timer <= 0:
                    fire_repulsors()
                elif e.key == ctrls["missile"] and campaign_intro_timer <= 0:
                    fire_missile()
                elif e.key == ctrls["ultimate"] and campaign_intro_timer <= 0:
                    trigger_ultimate()
                elif e.key == ctrls["warp"] and obj_done:
                    complete_current_mission()
                elif e.key in (pygame.K_EQUALS, pygame.K_PLUS, pygame.K_KP_PLUS):
                    zoom = min(1.25, zoom + 0.05)
                elif e.key in (pygame.K_MINUS, pygame.K_KP_MINUS):
                    zoom = max(0.65, zoom - 0.05)
                elif e.key in (pygame.K_PERIOD, pygame.K_RIGHTBRACKET):
                    speed = min(5.0, speed + 0.25)
                elif e.key in (pygame.K_COMMA, pygame.K_LEFTBRACKET):
                    speed = max(0.25, speed - 0.25)
            elif game_state == "MISSION_COMPLETE" and overlay_screen is None:
                if e.key in (pygame.K_RETURN, pygame.K_SPACE, ctrls["warp"]):
                    mission_i += 1
                    start_mission(mission_i, full_reset_run=False, show_intro=False)
                elif e.key == pygame.K_b:
                    prev_overlay = None
                    overlay_screen = "HANGAR"
            elif game_state in ("DESTROYED", "VICTORY") and overlay_screen is None:
                if e.key == pygame.K_r:
                    start_mission(mission_i, full_reset_run=False, show_intro=False)
                elif e.key == pygame.K_b:
                    prev_overlay = None
                    overlay_screen = "HANGAR"

        elif e.type == pygame.MOUSEBUTTONUP:
            if e.button == 1 and joystick_active:
                deactivate_mouse_joystick()
        elif e.type == pygame.MOUSEBUTTONDOWN:
            if game_state == "INSTRUCTIONS" and overlay_screen is None:
                continue
            mv = screen_to_virtual(*e.pos)
            if e.button == 1:
                if "confirm" in ui_rects:
                    if ui_rects["confirm"]["yes"].collidepoint(mv):
                        play_sfx(SFX_CLICK)
                        if overlay_screen == "CONFIRM_QUIT":
                            sync_save_progress()
                            keep_running = False
                        elif overlay_screen == "CONFIRM_MENU":
                            sync_save_progress()
                            overlay_screen = None
                            game_state = "MENU"
                        elif overlay_screen == "CONFIRM_RESTART":
                            overlay_screen = None
                            start_mission(mission_i, full_reset_run=False, show_intro=False)
                        elif overlay_screen == "CONFIRM_NEW_GAME":
                            overlay_screen = None
                            start_new_game_campaign()
                    elif ui_rects["confirm"]["no"].collidepoint(mv):
                        play_sfx(SFX_CLICK)
                        overlay_screen = prev_overlay

                elif "menu" in ui_rects:
                    mr = ui_rects["menu"]
                    if mr["new_game"].collidepoint(mv):
                        play_sfx(SFX_CLICK)
                        if has_saved_progress():
                            prev_overlay = None
                            overlay_screen = "CONFIRM_NEW_GAME"
                        else:
                            start_new_game_campaign()
                    elif mr["continue_game"].collidepoint(mv):
                        if has_saved_progress():
                            play_sfx(SFX_CLICK)
                            continue_saved_campaign()
                    elif mr["missions"].collidepoint(mv):
                        play_sfx(SFX_CLICK)
                        game_state = "MISSION_SELECT"
                    elif mr["hangar"].collidepoint(mv):
                        play_sfx(SFX_CLICK)
                        prev_overlay = None
                        overlay_screen = "HANGAR"
                    elif mr["achievements"].collidepoint(mv):
                        play_sfx(SFX_CLICK)
                        prev_overlay = None
                        overlay_screen = "ACHIEVEMENTS"
                    elif mr["settings"].collidepoint(mv):
                        play_sfx(SFX_CLICK)
                        prev_overlay = None
                        overlay_screen = "SETTINGS"
                    elif mr["credits"].collidepoint(mv):
                        play_sfx(SFX_CLICK)
                        prev_overlay = None
                        overlay_screen = "CREDITS"
                    elif mr["quit"].collidepoint(mv):
                        play_sfx(SFX_CLICK)
                        prev_overlay = None
                        overlay_screen = "CONFIRM_QUIT"

                elif "mselect" in ui_rects:
                    msr = ui_rects["mselect"]
                    if msr["back"].collidepoint(mv):
                        play_sfx(SFX_CLICK)
                        game_state = "MENU"
                    elif msr["diff"].collidepoint(mv):
                        play_sfx(SFX_CLICK)
                        settings["difficulty_idx"] = (settings.get("difficulty_idx", 1) + 1) % len(DIFFICULTIES)
                        write_save_data(save_data)
                    else:
                        for idx, (r, unlocked) in enumerate(msr["missions"]):
                            if unlocked and r.collidepoint(mv):
                                play_sfx(SFX_CLICK)
                                start_mission(idx, full_reset_run=(idx == 0), show_intro=False)
                                break

                elif "mcomplete" in ui_rects:
                    mcr = ui_rects["mcomplete"]
                    if mcr["next"].collidepoint(mv):
                        play_sfx(SFX_CLICK)
                        if mission_i + 1 < len(missions):
                            mission_i += 1
                            start_mission(mission_i, full_reset_run=False, show_intro=False)
                        else:
                            game_state = "VICTORY"
                    elif mcr["hangar"].collidepoint(mv):
                        play_sfx(SFX_CLICK)
                        prev_overlay = None
                        overlay_screen = "HANGAR"
                    elif mcr["menu"].collidepoint(mv):
                        play_sfx(SFX_CLICK)
                        game_state = "MENU"

                elif "hangar" in ui_rects:
                    hr = ui_rects["hangar"]
                    if hr["close"].collidepoint(mv):
                        play_sfx(SFX_CLICK)
                        overlay_screen = prev_overlay
                        prev_overlay = None
                    for idx, (r, unlocked) in enumerate(hr["ships"]):
                        if unlocked and r.collidepoint(mv):
                            ship_class_idx = idx
                            save_data["selected_ship"] = idx
                            if game_state == "PLAYING":
                                recompute_player_hull(heal_full=False)
                            write_save_data(save_data)
                            play_sfx(SFX_CLICK)
                            break
                    for r, btn_r, key in hr["upgrades"]:
                        if r.collidepoint(mv) or btn_r.collidepoint(mv):
                            buy_upgrade(key)
                            break

                elif "settings" in ui_rects:
                    sr = ui_rects["settings"]
                    for tb, r in sr["tabs"].items():
                        if r.collidepoint(mv):
                            settings_tab = tb
                            rebinding_action = None
                            play_sfx(SFX_CLICK)
                    acts = sr["actions"]
                    if "back" in acts and acts["back"].collidepoint(mv):
                        play_sfx(SFX_CLICK)
                        rebinding_action = None
                        write_save_data(save_data)
                        overlay_screen = prev_overlay
                        prev_overlay = None
                    elif "display_mode" in acts and acts["display_mode"].collidepoint(mv):
                        modes = ["windowed", "borderless", "fullscreen"]
                        cur = settings.get("display_mode", "windowed")
                        settings["display_mode"] = modes[(modes.index(cur) + 1) % len(modes)]
                        apply_display_mode()
                        write_save_data(save_data)
                        play_sfx(SFX_CLICK)
                    elif "resolution" in acts and acts["resolution"].collidepoint(mv):
                        settings["res_index"] = (settings.get("res_index", 1) + 1) % len(RESOLUTIONS)
                        apply_display_mode()
                        write_save_data(save_data)
                        play_sfx(SFX_CLICK)
                    elif "labels" in acts and acts["labels"].collidepoint(mv):
                        settings["labels"] = not settings.get("labels", True)
                        write_save_data(save_data)
                        play_sfx(SFX_CLICK)
                    elif "mute" in acts and acts["mute"].collidepoint(mv):
                        settings["muted"] = not settings.get("muted", False)
                        apply_audio_volumes()
                        write_save_data(save_data)
                        play_sfx(SFX_CLICK)
                    elif "difficulty" in acts and acts["difficulty"].collidepoint(mv):
                        settings["difficulty_idx"] = (settings.get("difficulty_idx", 1) + 1) % len(DIFFICULTIES)
                        write_save_data(save_data)
                        play_sfx(SFX_CLICK)
                    elif "screen_shake" in acts and acts["screen_shake"].collidepoint(mv):
                        settings["screen_shake"] = not settings.get("screen_shake", True)
                        write_save_data(save_data)
                        play_sfx(SFX_CLICK)
                    elif "particles" in acts and acts["particles"].collidepoint(mv):
                        settings["particles"] = not settings.get("particles", True)
                        write_save_data(save_data)
                        play_sfx(SFX_CLICK)
                    elif "restore_controls" in acts and acts["restore_controls"].collidepoint(mv):
                        settings["controls"] = dict(DEFAULT_CONTROLS)
                        rebinding_action = None
                        write_save_data(save_data)
                        play_sfx(SFX_PICKUP)
                    else:
                        for vkey in ("master_vol", "music_vol", "sfx_vol"):
                            if vkey + "_down" in acts and acts[vkey + "_down"].collidepoint(mv):
                                settings[vkey] = round(max(0.0, settings.get(vkey, 0.8) - 0.1), 2)
                                apply_audio_volumes()
                                write_save_data(save_data)
                                play_sfx(SFX_CLICK)
                            elif vkey + "_up" in acts and acts[vkey + "_up"].collidepoint(mv):
                                settings[vkey] = round(min(1.0, settings.get(vkey, 0.8) + 0.1), 2)
                                apply_audio_volumes()
                                write_save_data(save_data)
                                play_sfx(SFX_CLICK)
                        for act_k in CONTROL_LABELS:
                            rk = "rebind_" + act_k
                            if rk in acts and acts[rk].collidepoint(mv):
                                rebinding_action = act_k
                                play_sfx(SFX_CLICK)

                elif "achievements" in ui_rects:
                    if ui_rects["achievements"]["back"].collidepoint(mv):
                        play_sfx(SFX_CLICK)
                        overlay_screen = prev_overlay
                        prev_overlay = None

                elif "credits" in ui_rects:
                    if ui_rects["credits"]["back"].collidepoint(mv):
                        play_sfx(SFX_CLICK)
                        overlay_screen = prev_overlay
                        prev_overlay = None

                elif "pause" in ui_rects:
                    pr = ui_rects["pause"]
                    if pr["resume"].collidepoint(mv):
                        play_sfx(SFX_CLICK)
                        overlay_screen = None
                    elif pr["hangar"].collidepoint(mv):
                        play_sfx(SFX_CLICK)
                        prev_overlay = "PAUSE"
                        overlay_screen = "HANGAR"
                    elif pr["settings"].collidepoint(mv):
                        play_sfx(SFX_CLICK)
                        prev_overlay = "PAUSE"
                        overlay_screen = "SETTINGS"
                    elif pr["restart"].collidepoint(mv):
                        play_sfx(SFX_CLICK)
                        prev_overlay = "PAUSE"
                        overlay_screen = "CONFIRM_RESTART"
                    elif pr["menu"].collidepoint(mv):
                        play_sfx(SFX_CLICK)
                        prev_overlay = "PAUSE"
                        overlay_screen = "CONFIRM_MENU"

                elif "ending" in ui_rects:
                    er = ui_rects["ending"]
                    if er["retry"].collidepoint(mv):
                        play_sfx(SFX_CLICK)
                        start_mission(mission_i, full_reset_run=False, show_intro=False)
                    elif er["hangar"].collidepoint(mv):
                        play_sfx(SFX_CLICK)
                        prev_overlay = None
                        overlay_screen = "HANGAR"
                    elif er["menu"].collidepoint(mv):
                        play_sfx(SFX_CLICK)
                        game_state = "MENU"

                elif game_state == "PLAYING" and overlay_screen is None:
                    if "hud_hangar" in ui_rects and ui_rects["hud_hangar"].collidepoint(mv):
                        play_sfx(SFX_CLICK)
                        prev_overlay = None
                        overlay_screen = "HANGAR"
                    elif "hud_pause" in ui_rects and ui_rects["hud_pause"].collidepoint(mv):
                        play_sfx(SFX_CLICK)
                        overlay_screen = "PAUSE"
                    elif "planet_icon" in ui_rects and ui_rects["planet_icon"].collidepoint(mv):
                        play_sfx(SFX_CLICK)
                        planet_drawer_open = not planet_drawer_open
                    elif ui_rects.get("planet_close") and ui_rects["planet_close"].collidepoint(mv):
                        play_sfx(SFX_CLICK)
                        planet_drawer_open = False
                    elif ui_rects.get("planet_drawer") and ui_rects["planet_drawer"].collidepoint(mv):
                        pass
                    elif campaign_intro_timer > 0:
                        campaign_intro_timer = 0.0
                    elif area.collidepoint(mv):
                        activate_mouse_joystick(mv)
                        clicked_world = False
                        for i, p_item in enumerate(planets):
                            px, py = world_pos(i)
                            if math.hypot(mv[0] - px, mv[1] - py) < max(20, p_item["size"] + 14):
                                selected = i
                                clicked_world = True
                                play_sfx(SFX_CLICK)
                                break
                        if not clicked_world:
                            fire_repulsors()

            elif e.button == 3 and active_gameplay and area.collidepoint(mv):
                fire_missile()

    return keep_running


def main():
    clock = pygame.time.Clock()
    running = True
    while running:
        dt = min(clock.tick(60) / 1000.0, 0.04)
        events = pygame.event.get()
        keys_state = pygame.key.get_pressed()
        mouse_pos = pygame.mouse.get_pos()
        running = run_frame(dt, events, keys_state, mouse_pos)
        present_frame()
    pygame.quit()


if __name__ == "__main__":
    main()
