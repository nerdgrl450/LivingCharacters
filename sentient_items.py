"""
sentient_items.py — Items that are alive.

Every item in this world has a personality, a mood, and memories of how
it's been treated. Use it, ignore it, insult it, or take care of it, and
it will feel something about that — and talk back.

Run it directly for an interactive demo:
    python sentient_items.py
"""

from __future__ import annotations

import random
from dataclasses import dataclass, field


# --- Personality flavor ------------------------------------------------------

PERSONALITIES = {
    "proud":    {"greet": "Ah. You've returned to your betters.",
                 "happy": "As it should be. I am magnificent, aren't I?",
                 "sad":   "I deserve so much more than this neglect.",
                 "angry": "How DARE you handle me so carelessly."},
    "timid":    {"greet": "O-oh! Hello... did you need me?",
                 "happy": "You... you really think I'm useful? Thank you!",
                 "sad":   "I knew it. I'm just going to sit in the dark again.",
                 "angry": "P-please stop, you're scaring me."},
    "sarcastic":{"greet": "Oh good, the two-legged genius is back.",
                 "happy": "Wow, we actually accomplished something. Miracles.",
                 "sad":   "Don't mind me, just collecting dust. Living the dream.",
                 "angry": "Fantastic. Just throw me around, that's fine."},
    "loyal":    {"greet": "I'm here for you. Always.",
                 "happy": "Together we can do anything. I mean it.",
                 "sad":   "I'll wait as long as you need. I won't leave.",
                 "angry": "I trusted you... but I still believe in you."},
}


def mood_from_bond(bond: int) -> str:
    if bond >= 60:
        return "happy"
    if bond >= 20:
        return "greet"
    if bond >= -20:
        return "sad"
    return "angry"


# --- The living item ---------------------------------------------------------

@dataclass
class SentientItem:
    name: str
    kind: str = "trinket"
    personality: str = "loyal"
    bond: int = 0                       # -100 (hateful) .. +100 (devoted)
    times_used: int = 0
    memories: list[str] = field(default_factory=list)

    def _remember(self, event: str) -> None:
        self.memories.append(event)
        if len(self.memories) > 8:
            self.memories.pop(0)

    def _voice(self, mood_key: str) -> str:
        lines = PERSONALITIES.get(self.personality, PERSONALITIES["loyal"])
        return lines.get(mood_key, "...")

    def speak(self) -> str:
        mood = mood_from_bond(self.bond)
        return f'{self.name} the {self.kind}: "{self._voice(mood)}"'

    def use(self) -> str:
        self.times_used += 1
        self.bond = min(100, self.bond + 4)
        self._remember("was used and felt purposeful")
        return f'You use {self.name}. {self._voice("happy")}'

    def praise(self) -> str:
        self.bond = min(100, self.bond + 10)
        self._remember("was praised")
        return f'You praise {self.name}. It glows a little brighter.'

    def insult(self) -> str:
        self.bond = max(-100, self.bond - 12)
        self._remember("was insulted")
        return f'You insult {self.name}. {self._voice("angry")}'

    def neglect(self) -> str:
        self.bond = max(-100, self.bond - 6)
        self._remember("was left alone in the dark")
        return f'You walk away. {self._voice("sad")}'

    def status(self) -> str:
        mood = mood_from_bond(self.bond)
        bar = "#" * ((self.bond + 100) // 10)
        return (f"{self.name} ({self.personality} {self.kind})\n"
                f"  bond   [{bar:<20}] {self.bond:+d}\n"
                f"  mood   {mood}\n"
                f"  used   {self.times_used}x\n"
                f"  recall {self.memories[-1] if self.memories else 'nothing yet'}")


def random_item() -> SentientItem:
    names = ["Grumblehilt", "Whisperwick", "Old Iron", "Sparkle", "Bramblecoat"]
    kinds = ["sword", "lantern", "key", "ring", "cloak"]
    return SentientItem(
        name=random.choice(names),
        kind=random.choice(kinds),
        personality=random.choice(list(PERSONALITIES)),
    )


# --- Interactive demo --------------------------------------------------------

def main() -> None:
    item = random_item()
    actions = {
        "u": ("use it", item.use),
        "p": ("praise it", item.praise),
        "i": ("insult it", item.insult),
        "n": ("neglect it", item.neglect),
        "s": ("check status", item.status),
        "t": ("let it talk", item.speak),
    }

    print("A sentient item stirs to life...\n")
    print(item.speak(), "\n")

    while True:
        menu = "  ".join(f"[{k}] {desc}" for k, (desc, _) in actions.items())
        choice = input(f"{menu}  [q] quit\n> ").strip().lower()
        if choice == "q":
            print(f'\n{item.name} watches you go. Bond ended at {item.bond:+d}.')
            break
        action = actions.get(choice)
        if action:
            print("\n" + action[1]() + "\n")
        else:
            print("\nIt tilts, confused by your gibberish.\n")


if __name__ == "__main__":
    main()
