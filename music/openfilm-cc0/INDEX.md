# OpenFilm CC0 sounds (pulled Nov 28 2026)

Source: OpenFilm's own library (openfilm/openfilm, packages/openfilm/library/LICENSE.md). The sounds and music are dedicated to the public domain under CC0 1.0: any use, commercial too, no credit needed. Licence text: LICENSE-openfilm-library.md in this folder.
Files came from https://openfilm.dev/library/audio/<music|sfx>/<file> through the fetch-batch workflow (the cloud shell cannot reach that host; the runner can).

How to get more: in any folder holding a film.html, `npx -y openfilm@latest get music-search --prompt "<words>" --sec 55 --limit 6` (or `sfx-search`) lists matches with ids (the catalogue is offline: 1,222 music tracks, 5,436 sound effects). Then dispatch fetch-batch.yml with one URL per line and copy the files here. Add a row below for every file.

Voice room = how much of the track's energy sits in the voice range (300-3400 Hz) against the whole track; a more negative number leaves more room for a voice. Loudness is the file as delivered: set the bed level in the mix (Starhead rule Nov 27: bed 6+ dB lower around reference words) and re-measure.

Standing choices these do not change: day verse cards are the voice alone, night verse cards keep the rain bed (Neko, Nov 5 2026). These are for hook Shorts, long videos, skits and client ads.

## Music

| File | Name | Length | LUFS | Peak dBFS | Voice room dB | BPM | Tags |
|---|---|---|---|---|---|---|---|
| music/quiet-reading-room-piano-3da746.mp3 | Quiet reading room piano | 1:00 | -21.3 | -3.7 | -6.7 | - | calm, emotional, piano, morning |
| music/hopeful-ambient-pads-348bc0.mp3 | Hopeful ambient pads | 1:04 | -16.4 | -1.1 | -5.6 | 80 | calm, uplifting, ambient, synth, background |
| music/muted-upright-piano-3a48d8.mp3 | Muted upright piano | 1:00 | -22.1 | -4.0 | -5.4 | 70 | calm, piano, morning, background |
| music/quiet-weekday-morning-piano-8fcf0c.mp3 | Quiet weekday morning piano | 1:00 | -22.7 | -3.3 | -4.7 | - | calm, piano, morning, background |
| music/sparse-felt-piano-return-5006dd.mp3 | Sparse felt piano return | 1:00 | -23.8 | -6.7 | -4.4 | 76 | calm, minimal, piano, morning, background |
| music/warm-ambient-pads-8a6f09.mp3 | Warm ambient pads | 0:55 | -17.1 | -2.6 | -4.2 | 93 | calm, warm, ambient, synth, background |
| music/steady-piano-and-strings-f401e3.mp3 | Steady Piano And Strings | 1:00 | -15.7 | -1.1 | -3.6 | 90 | warm, focused, piano, strings, morning |
| music/gentle-ambient-piano-e3ba57.mp3 | Gentle ambient piano | 1:00 | -15.5 | -1.1 | -3.6 | 119 | calm, ambient, piano, morning, background |
| music/soft-ambient-pads-3ed563.mp3 | Soft ambient pads | 1:07 | -15.4 | 0.5 | -2.8 | 85 | calm, ambient, synth, background, ambience |
| music/warm-cello-finale-505ec3.mp3 | Warm cello finale | 1:00 | -20.2 | -5.9 | -2.6 | 92 | warm, strings, outro, background, vlog |
| music/night-lullaby-ambient-pads-de90d6.mp3 | Night lullaby ambient pads | 0:56 | -15.5 | -1.3 | -2.3 | 119 | calm, ambient, synth, night, background |
| music/soft-ambient-pad-loop-38885e.mp3 | Soft ambient pad loop | 0:30 | -22.9 | -2.6 | -1.1 | - | calm, ambient, synth, background, meditation |

## Sound effects

| File | Name | Length s | LUFS | Peak dBFS | Tags |
|---|---|---|---|---|---|
| sfx/soft-air-whoosh-reveal-367a40.mp3 | Soft air whoosh reveal | 2.5 | -15.2 | -0.4 | trailer, logo, transition, whoosh |
| sfx/soft-airy-whoosh-5619b8.mp3 | Soft airy whoosh | 1.2 | -17.0 | -1.5 | dreamy, transition, whoosh |
| sfx/warm-soft-bell-chime-81c1a4.mp3 | Warm soft bell chime | 2.5 | -23.9 | -10.6 | warm, bells, chime, sting |
| sfx/gentle-confirm-chime-ac25c7.mp3 | Gentle confirm chime | 2.5 | -13.5 | -0.3 | bells, chime, sting |
| sfx/paper-page-turn-345463.mp3 | Paper page turn | 2.5 | -31.2 | -11.1 | paper, foley |
| sfx/cinematic-low-impact-hit-d87f8c.mp3 | Cinematic low impact hit | 1.6 | -27.2 | -10.7 | cinematic, impact |
| sfx/soft-cinematic-thud-0468b7.mp3 | Soft cinematic thud | 2.5 | -30.2 | -11.0 | cinematic, impact |
| sfx/harbor-waves-at-dusk-ad4b50.mp3 | Harbor waves at dusk | 12.0 | -44.6 | -30.6 | night, nature, water |
| sfx/calm-morning-sea-swell-14fcac.mp3 | Calm morning sea swell | 12.0 | -32.6 | -19.4 | calm, emotional, morning, nature, riser |

Watch: music/soft-ambient-pads-3ed563.mp3 peaks above 0 dBFS as delivered; turn it down before any mix.
