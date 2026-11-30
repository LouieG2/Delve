# Delve

A turn-based roguelike that runs in the browser. Pick a Warrior, Mage or Ranger, go down ten randomly generated floors, and take the Heart of the Deep from the Lich King.

## Play

Open `index.html` in a browser. It is a single self-contained file with the sprite sheets embedded.

## Auto-play

Click **Watch the bot play** on the title screen, or **Auto-play** on the map during a run, and a bot plays for you. It explores, fights, loots, identifies potions and scrolls, equips upgrades, shops with the merchant and heads for the stairs. The speed button cycles Slow, Normal, Fast and Turbo. When a run ends it starts a new one and keeps a tally of runs, wins and deepest floor.

## Controls

| Key | Action |
|---|---|
| Arrows / WASD | Move; walk into monsters, chests, pots and fountains to use them |
| Q E Z C (or numpad, Y U B N) | Move diagonally |
| Click / tap | Travel, attack, or shoot a visible monster |
| F | Aim bow or staff (Tab: next target, F/Enter: fire) |
| Space / . | Wait a turn |
| R | Rest until healed |
| > / Enter | Take the stairs down |
| 1–9 | Use the item in that pack slot |
| P | Turn auto-play on or off (any other key takes back control) |

## Editing

- `src.html`: the game source (HTML, CSS and JS), with placeholders for the assets
- `icons16.png`, `tiles16.png`: the sprite sheets
- `iconmap.json`: icon name → cell in `icons16.png`
- `build.py`: inlines the sprites and icon map into `index.html`

After editing `src.html`, run:

```
python3 build.py
```

## Credits

- Item icons: [Kyrise's 16x16 RPG Icon Pack](https://kyrise.itch.io/kyrises-free-16x16-rpg-icon-pack) by Kyrise, CC BY 4.0
- Tiles and characters: ufeff tiles v2 by ufeff, CC0
