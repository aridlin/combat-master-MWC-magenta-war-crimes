# Combat Master MWC (Magenta War Crimes)

Native Linux visual-asset experiments for **Combat Master**: deterministic
halftone retextures, an M1A0 ginger Lynx cat gun, authored weapon replacements, sky cubemaps, character replacements, and offline sight customization through an FT mod manager.

![MWC gameplay: magenta arms, orange weapon and simplified world surfaces](docs/screenshots/ship-deck.jpg)

The screenshot comes from user-recorded gameplay. It demonstrates the
retexture work, not the cat prototype. More captures are in
[the screenshot gallery](docs/screenshots/README.md).

## Current state

The Season 6 preview targets Linux Steam build **27699603**. It adds Pokrovsk terrain and sky materials, the racing collection, Mercy Racer and Vixen Racer, and refreshed Ghost bindings. The installer checks the backup build before recovery.

**Upgrading from an earlier build?** Keep your old backups. Start with original Steam files for build 27699603 and use a fresh [installer state directory](installer/README.md) with `--state`. Use that same directory on subsequent launches. A Steam patch can replace only some modded files. Verify game files in Steam before taking the new snapshot if any earlier mods remain. Never restore an older build’s bundles over Season 6.

| Feature | State |
| --- | --- |
| Fine / Quiet Light-Dot Halftone | Implemented and applied locally; gameplay captures available |
| Authored weapon upgrades | Scorpion, fishing rod, toaster and MP7 power nailer installed/file-verified. Local TF2 Medigun visual also installed. Native offline armory/showcase appearance checked for Scorpion, rod, nailer and toaster; ADS/reload and Medigun world appearance pending. |
| Sonic impact grenade | Current spin-ball mesh appears at the actual Impact Grenade catalogue entry and native showcase. [Rotated lighting quality](docs/sonic-impact-native-review.md), held/thrown behavior and optional sounds remain open. |
| Minecraft-style sky | Independent sky-only module; v0.1.3 includes expanded coverage. Installed native Parvis check shows square clouds alongside the existing halftone terrain. Six-sided maps, sun/moon and broader exposure review remain pending. |
| Operator expansion | Dozer/Shrek retained; magenta Ranger now uses the armored human Grapple. Female Pulse Blade and legacy Stim remain independent choices. Matching slimmer arms and matte materials are installed. Fishguy, all nine TF2 mercenaries, Mario and Steve are optional per-operator choices. Native menus and stationary Grapple arms checked; [serialized TF2 world-clip review](docs/world-serialized-clip-review.md) available. Full native animation, ADS/reload and helicopter acceptance pending. |
| FT mod manager | Individual cards, previews, per-operator assignments and independent magenta controls; verified backups/transactions. Linux UI tested; Windows VM UI/preferences/runtime checked; Windows game edits untested. |
| Optional Minigun audio | Local vanilla TF2 and Audiojungle excerpts have explicit slot conflict handling and private build/removal checks. Included as optional local-source modules in v0.1.10-preview; native in-game audition remains pending. |
| Shared albedo separation | Implemented with category-specific copies and verified material bindings |
| Map texture arrays | Implemented for five inspected BC7 albedo arrays, 58 layers |
| Lynx cat geometry | Actual M1A0 ginger cat imported locally; original tail and full body preserved |
| Lynx bundle prototype | M1A0 v5 installed; full rear body/tail visible in native armory; current first-person testing pending |
| Procedural fallback | Earlier gray-cat showcase verified; source OBJ/GLB remains available |
| Cat firing, reload, ADS and muzzle alignment | **Not verified**; isolated guest profile has the weapon locked |
| Bright blue CombatZone loot crates | Three materials installed and file-verified; world appearance not yet tested |
| Steg Spikes visual replacement | Conventional notch and post installed; game-visible alignment unverified |
| Reticle pictures | 41 mapped to Sun; seven requested names preserved |
| Helicopter glass | Little Bird window material cleared across 27 render bindings; file-verified, visual testing pending |
| Lynx cat audio | Seven shot/reload/bolt samples replaced with addon cat noises; exact PCM/FMOD round-trip, in-game audition pending |
| FOV management / crosshair overlay | Not implemented in this repository |

The inspected build is Steam **2281730**, build **27699603**, native Linux
Unity **6000.3.29f1 / IL2CPP**. Unknown builds stop at the version/hash guards.
There is no Mono loader, process injection, network modification or integrity
bypass. Use these experiments offline or in an explicitly authorized setup.

The v0.1.3 preview supports separately imported armored Grapple and female Pulse Blade pilots; see [native pilot import and test status](docs/titanfall-native-import.md). Public packages require prepared local pilot sources; the direct Steam decoder remains a separate development tool.

[Download v0.1.13-preview for Linux or Windows](https://github.com/aridlin/combat-master-MWC-magenta-war-crimes/releases/tag/v0.1.13-preview). The release includes checksums and a validation report. Windows game edits and Season 6 match gameplay remain unverified. Read the [native operator review](docs/operator-runtime-review.md) for material/headwear fixes, Fishguy wrist fitting and remaining deformation limits; each release identifies its source revision.

## Setup

Use Python 3.12, a native Linux Steam installation, and enough space for
original snapshots and staged bundles. Original game bundles are excluded; the installer builds from the user's own Steam files. Third-party assets retain their own licenses.

```sh
python3.12 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python configure.py
.venv/bin/python -m unittest discover -s tests -v
```

`configure.py` finds Steam libraries and creates an ignored `halftone.json`.
If several installs exist, select one with `--library /path/to/SteamLibrary`.
To build from an existing original snapshot rather than an already modded
installation, add `--original-bundles /path/to/original/bundle/tree`.

## Halftone workflow

```sh
.venv/bin/python halftone_cli.py generate-textures
.venv/bin/python halftone_cli.py scan-assets
.venv/bin/python halftone_cli.py classify-assets
.venv/bin/python halftone_cli.py apply-textures --dry-run
.venv/bin/python halftone_cli.py apply-textures
.venv/bin/python halftone_cli.py apply-array-textures
.venv/bin/python halftone_cli.py separate-shared-albedos
.venv/bin/python halftone_cli.py verify-bundles
```

Review the classification and staged output before installing:

```sh
.venv/bin/python deploy_halftone.py install --dry-run
.venv/bin/python deploy_halftone.py install
# Restore the exact preinstall state:
.venv/bin/python deploy_halftone.py restore
```

Installation closes the identified game process, snapshots the installed
files, replaces verified bundles, and records hashes in a deployment journal.
It does not launch the game. Unknown installed hashes are rejected. The cat
prototype, sights and blue crate module must be restored before replacing the underlying halftone stack.

## Exact visual preset

![Exact source texture: characters](assets/halftone/characters.png)

Eight canonical RGB images use a 512×512 tile, regular square lattice,
32-pixel pitch, integer radius 3, and `np.rint(base + (255-base)*0.18)` dot
colors. Dots occupy exactly **2.83203125%** of the source. There is no noise,
Bayer matrix, source-luminance modulation, emission or baked lighting.

| Category | Base sRGB |
| --- | --- |
| Characters, arms and equipment | `#FF00FF` |
| Weapons and attachments | `#FF8500` |
| Vegetation | `#439B45` |
| Sheet metal | `#87939B` |
| Concrete | `#B5ADA0` |
| Wood | `#98663D` |
| Dirt/gravel | `#796B50` |
| Glass | `#65C9D6` |

Unknown props use an explicit neutral concrete fallback in the full-surface
preset. Mixed atlases/layers receive documented whole-surface approximations;
the tool does not infer semantic regions inside an atlas. UI, effects,
normals, masks, packed material maps and baked lighting remain separate.

On Steam build 27699603, the full preset changed 5,845 individual albedos
and created 16 category-specific copies of nine shared textures. It rebound
43 material slots and preserved transparency through all 58 array layers.
The Pokrovsk terrain uses eight diffuse layers. Its normal and occlusion
array remains unchanged. Counts apply to this Linux build.

Original UVs and material tiling determine physical scale. The requested
1.28-meter tile is **not** a measured world-space result. Compression,
filtering and lighting introduce colors beyond the two exact source RGBs.
RGBA array conversion preserves every decoded alpha mip but adds about
184 MiB of texture storage. Frame-time/VRAM behavior has not been measured.

## Actual M1A0 ginger Lynx

The current local model is the actual M1A0 ginger cat, imported from the
user's Steam addon. Its full original body and tail are retained. The
third-party source assets are kept local. See [local import instructions and
credits](docs/m1a0-local-import.md). Current v5 hipfire, ADS and reload placement
remain unverified; the earlier gray-cat screenshot below is a fallback test.

## Sight customization

Steg Spikes receives a conventional rear notch/front post at its existing aim
point. Forty-one reticle pictures use Sun; Red Dot, Red Arrow, Toxic Tris,
Blue Dot, Circle Dot, Sun and Pulse are preserved. See [build, installation,
verification and layered rollback](docs/sight-customization.md). Both sight
features are installed and file-verified, with game-visible testing pending.

## Lynx cat audio

The independent [audio module](docs/cat-audio.md) replaces only the Lynx's
seven existing shot/reload/bolt samples with cat sounds from the local M1A0
addon. Slot durations, event references, pitch and spatial settings remain
unchanged. No animation, weapon stats, firing or reload logic is modified.

## Helicopter windows

The Little Bird glass material contributes zero visible color/opacity across
27 render bindings, while body materials, frames, collision and scripts remain
unchanged. The separate module builds on the installed blue-crate baseline:

```sh
.venv/bin/python helicopter_windows.py prepare
.venv/bin/python helicopter_windows.py build
.venv/bin/python helicopter_windows.py verify
.venv/bin/python helicopter_windows.py install
.venv/bin/python helicopter_windows.py restore
```

Actual in-game window visibility is still unverified. Restore helicopter
windows before the blue crate module. Full layer order is recorded in
[the current rollback guide](docs/restoration.md).

## Four original weapon models

The Scorpion Evo now has a scorpion model, Kar98k a fishing rod, MP7 a nail gun,
and P90 a toaster. These original rigid visual prototypes are installed and
file-verified. Their geometry and palettes are exported as OBJ and standalone
GLB. See [previews, build instructions and rollback](docs/weapon-models.md).

Actual hipfire/ADS placement, animation appearance and first/third-person/LOD
transitions remain unverified. Shared sights are retained; original game
meshes, collision, scripts, animations, audio and weapon stats stay intact.
Each model can be independently selected when building a fresh variant.

## Other weapon concepts

[The model shortlist](docs/weapon-model-ideas.md) records the implemented four
prototypes plus remaining goose, plunger and other visual concepts. Those
remaining concepts are not implemented.

## Original procedural fallback cat

![Original procedural cat mesh preview, not an in-game screenshot](assets/cat/preview.png)

The original cat has **3,690 vertices and 7,106 triangles**. It is attached
as a separate rigid visual child to both inspected Lynx roots. Dedicated
empty render-mesh copies replace 111 Lynx-specific render bindings, and all
Lynx-specific renderers are disabled, including initially empty renderers
that the game populates at runtime. The original
meshes remain available to collision and other references. Shared optics
remain. Existing weapon bones, transforms, animations, sounds, scripts and
muzzle nodes keep their original data.

```sh
.venv/bin/python catgun_cli.py model
.venv/bin/python catgun_cli.py build
.venv/bin/python catgun_cli.py verify
# Explicitly opt into the offline prototype:
.venv/bin/python catgun_cli.py install --dry-run
.venv/bin/python catgun_cli.py install
.venv/bin/python catgun_cli.py restore
```

`catgun.json` controls position, quaternion rotation (x, y, z, w), and scale. Use a fresh output/backup directory
for a new variant. File-level verification checks the new vertex/normal/UV/
index data after reopening, all new local asset references, exact original
object bytes, and the narrow set of permitted visual changes.

The earlier procedural fallback rendered in the actual native Linux armory and showcase preview.
The first test caught a perpendicular cat and visible receiver/magazine;
subsequent builds corrected orientation and disabled runtime-populated visual
renderers. The shared scope intentionally remains.

![Actual offline Lynx showcase screenshot](docs/screenshots/lynx-cat-showcase.png)

**This remains a prototype.** Firing, reload, mouth/muzzle alignment,
scope/ADS clearance, first/third-person behavior and LOD transitions are
unverified. The network-isolated guest profile could preview the Lynx but
could not equip it because it is locked. No unlock/profile edits were made.
See [the native test record](docs/native-validation.md).

## Bright blue CombatZone crates

`crate-colors.json` selects bright blue `#008CFF` with the existing quiet dots.
The module gives the three `Box-1`, `Box-2`, and `Box-3` MilitaryCrate loot
materials dedicated albedo copies. Other users of the old textures retain
their existing colors. Alpha, normal maps, lighting, geometry, interaction
and loot data remain unchanged. Generic decorative boxes and store crates
are outside this selection.

Build the full halftone baseline first, then:

```sh
.venv/bin/python crate_colors.py build
.venv/bin/python crate_colors.py verify
.venv/bin/python crate_colors.py install --dry-run
.venv/bin/python crate_colors.py install
.venv/bin/python crate_colors.py restore
```

The three materials are installed and hash-verified locally. Their actual
appearance in the CombatZone map has not been visually tested. Restore both
crate and cat modules before restoring the underlying halftone installation.

## Layout

```text
halftone/              generation, asset scan, classification, encoding, verification
catgun/                original geometry, Unity mesh serialization, reversible deployment
assets/cat/            original OBJ, GLB, palette and clearly labeled previews
config/                portable palette/rules and inspected array-layer mapping
tests/                 deterministic pattern, classification, alpha, material and mesh tests
docs/screenshots/      curated stills from user-provided gameplay recordings
```

Game bundles, original backups, account-specific configuration, raw clips and
local scan reports are ignored. The MIT license covers original code and
procedural assets; the game and captured game content retain their own owners.

## 2026-11-03 expansion

Authored Scorpion, fishing rod, P90 toaster and MP7 nailer models replace the earlier procedural prototypes. The Lynx cat/audio remain preserved. Operator and weapon implementations now have native menu/range checks with explicit animation limits; see [current expansion status](docs/expansion.md), [weapon attribution](assets/authored-weapons/ATTRIBUTION.md) and [installer instructions](installer/README.md).

Current operator sources, credits and acceptance limits are in [the operator expansion report](docs/operator-expansion.md). The source test suite has 181 tests: 180 pass and one existing data-dependent test is skipped. Color controls distinguish replacement models from unmodified in-game operator models. Matching first-person arms remain independently selectable; full grip/ADS/reload acceptance is pending.

Portable preview downloads: [v0.1.10 Linux and Windows installers](https://github.com/aridlin/combat-master-MWC-magenta-war-crimes/releases/tag/v0.1.10-preview). Extract the whole archive and retain your existing state/backups. Public builds import local M1A0, TF2, prepared Titanfall and Minecraft sources where required.

This preview includes actual local [viewmodel arms for all nine TF2 classes](docs/tf2-first-person-review.md), optional [TF2 Medigun audio](docs/tf2-audio.md) and [Audiojungle excerpts](docs/audiojungle-local-import.md). The two Minigun audio packs conflict explicitly. Native stationary arm captures, packaged Linux apply/restoration and Windows runtime checks pass; full animations and native audio audition remain pending.

The independent sky toggle now supports [local classic Minecraft artwork](docs/minecraft-local-sky.md), with bright blue sky, square clouds and sun observed in native Parvis. Source artwork remains local. A later native Parvis overlay also retained the installed halftone terrain, magenta arms and gold attachments. Six-sided maps, nighttime, all-map coverage and a full saved-selection rebuild remain unaccepted. The [package hashes and runtime checks](docs/minecraft-local-sky-installer-verification.json) distinguish Linux tests from Windows tests under Wine.

Source extends the [native-reviewed fingertip correction to all nine TF2 classes](docs/tf2-fingertip-native-verification.json), alongside Fishguy. Fingers protrude less beside the MP.V in stationary ADS; wrist/cuff issues and full grip/animation acceptance remain open. [v0.1.8-preview installers](https://github.com/aridlin/combat-master-MWC-magenta-war-crimes/releases/tag/v0.1.8-preview) include the all-class correction, with native capture and packaged apply/restoration checks.

The later [fingertip radius correction](docs/fingertip-radius-review.md) preserves the cap direction during slimming. [v0.1.10-preview installers](https://github.com/aridlin/combat-master-MWC-magenta-war-crimes/releases/tag/v0.1.10-preview) include it after paired stationary native checks for all nine TF2 classes, with Linux and Windows-runtime apply/restore checks. Full grip/animation and native Windows game acceptance remain open.

[v0.1.11-preview](https://github.com/aridlin/combat-master-MWC-magenta-war-crimes/releases/tag/v0.1.11-preview) adds **Preview sounds** to both local audio cards. The installer opens a private audition without changing selections, applying mods or closing the game. [Preview details and verified limits](docs/audio-previews.md) distinguish exact clip exports from in-game listening and native Windows acceptance. Existing models, operator fitting and Lynx audio remain unchanged.
