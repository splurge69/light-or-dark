# The light scale

Every style in every guide has a light score from 0 (darkest) to 10 (lightest). Since 18 Dec 2026 all guides share **one scale**. A 7 in Christmas music feels as light as a 7 in Metal. Scores are no longer stretched to fill 0 to 10 inside each guide. A guide that is mostly bright sits mostly high, and a mostly dark one sits mostly low. That lets the menu, the home page map, artist verdicts and the concepts compare guides honestly.

Every new guide is scored against this page. Any change to the scale or its anchors is made here first.

## What the score measures

The score is how light or dark a style *feels* to a casual listener:

- **Mood:** joy, warmth and play against dread, grief, menace and anger.
- **Sound:** major or minor, consonant or dissonant, bright or heavy and distorted timbre, open space or crushing density.
- **Subject:** celebration and romance against death, violence and despair.

Tempo is not part of it, because tempo is the other axis. A fast style can be dark (thrash) and a slow one light (a lullaby).

## The bands

| Score | Label | Feels | Anchors (from `src/shared.json`, the same in every guide) |
|---|---|---|---|
| 9 to 10 | Pure joy | Pure joy, party, sunshine | Disco 9.6, Tropical house 9.6, Axé 9.5, New York garage 9.1 |
| 8 to 9 | Bright | Bright, upbeat, warm | Power pop 8.9, Western swing 8.9, Britpop 8.6, UK garage 8.6, Jump blues 8.5, French touch 8.5, Balearic 8.2 |
| 7 to 8 | Light | Light with some depth | Italo disco 8.0, Folk rock 7.9, Chicago house 7.9, Wall of Sound 7.8, Amapiano 7.7, City pop 7.4, Chillwave 7.2, Choro 7.0 |
| 6 to 7 | Mellow | Mellow, bittersweet, leaning light | Garage rock 6.8, Minimalism 6.8, Bossa nova 6.6, Deep house 6.4, Reggaeton 6.4, Bedroom pop 6.2 |
| 5 to 6 | In between | In between, cool, wistful | Dream pop 5.9, Indie folk 5.7, Broken beat 5.6, Tropicália 5.4, MPB 5.2, Tech house 5.0 |
| 4 to 5 | Moody | Moody, melancholy, tense | Alternative rock 4.8, Math rock 4.8, Shoegaze 4.6, Classic blues 4.5, Modern classical 4.5, Krautrock 4.4, Synthwave 4.2 |
| 3 to 4 | Dark | Dark, heavy, brooding | Glitch 3.8, Djent 3.8, Post-rock 3.6, Proto-punk 3.4, Metalcore 3.2, Heavy metal 3.0 |
| 2 to 3 | Very dark | Very dark, aggressive or bleak | Nu metal 2.8, Latin trap 2.8, Gqom 2.7, Hardcore punk 2.6, Thrash metal 2.5, Post-punk 2.4, Grunge 2.4, Free improvisation 2.2 |
| 0 to 2 | Extreme | Extreme: dread, noise, horror | Grindcore 1.4, Death metal 1.2, Doom metal 1.2, Dark ambient 0.8, Japanoise 0.7 |

Each style's card shows its band's label next to its tempo, from Pure joy at the light end to Extreme at the dark end.

## Rules

- **Score against the anchors, not the guide.** Ask "is this lighter or darker than Bossa nova (6.6)?", not "where does this rank in my guide?". Don't stretch a guide to use the whole scale.
- **Shared styles are fixed.** A style in more than one guide keeps one value in `src/shared.json`, and `build.py` checks it. Change it there and in every guide together.
- **One decimal place.** Scores run from 0.0 to 10.0.
- **Typical, not extreme.** Score the style's typical record, not its brightest or darkest one.
- **Sad songs inside a happy genre still score dark.** Christmas blues sits near Classic blues, not near Christmas pop.
- **Check the build after rescoring.** Run `python3 build.py` and look at the guide's chart on desktop and phone. Dots that move can crowd labels.
