# Assets für die Kurse

Grafiken von [Kenney](https://kenney.nl), Lizenz CC0 (frei verwendbar, auch ohne Namensnennung).
Die Lizenz liegt in jedem Ordner in `License.txt`.

| Ordner | Art | Inhalt |
|---|---|---|
| `kenney-tiny-dungeon` | 2D | Kerker, Kacheln 16 × 16 Pixel |
| `kenney-roguelike-indoors` | 2D | Innenräume, Kacheln 16 × 16 Pixel, 1 Pixel Rand |
| `kenney-mini-dungeon` | 3D | Modelle im GLB-Format |

## In Godot verwenden

1. Kopiere den gewünschten Ordner in Deinen Projektordner.
2. Für 2D-Pixelgrafik: Stelle unter *Projekt → Projekteinstellungen → Rendering → Texturen* den
   *Default Texture Filter* auf *Nearest*. Sonst sehen die Bilder unscharf aus.
3. TileSet mit Kachelgröße 16 × 16 anlegen:
   - Tiny Dungeon: `Tilemap/tilemap_packed.png` (ohne Abstand).
   - Roguelike Indoors: `Tilesheets/roguelikeIndoor_transparent.png` (Abstand 1 × 1).
