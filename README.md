# Pitch

A pitch trainer for practising choir parts. It runs in the browser, needs no server and no account, and can be installed on a phone like an app.

Your voice is detected with the YIN algorithm and drawn as a line against a semitone grid. Load a MIDI file of your part and the target notes appear on the same grid, scrolling towards you, with the line coloured by how far you are from the note you should be singing: green within 15 cents, amber within 30, red beyond that.

## Use it

1. Open the published page (see **Hosting**) in Chrome, Edge, Firefox or Safari.
2. Press **Start listening** and allow the microphone, then sing. The right edge of the trace is now. This is the free tuner.
3. To practise a part, press **Load score** and choose a file (MuseScore, MusicXML or MIDI). Pick your part if the file has several.
4. Press **Play**. A one-bar count-in clicks, then the notes of your part scroll in from the right and the guide tone plays them. Sing along and watch the line.

On a phone, use the browser menu and choose **Add to Home screen** or **Install app**. After the first visit it also works offline.

### Loading a MuseScore or MusicXML file

You can load a MuseScore file (`.mscz`, `.mscx`) or MusicXML (`.musicxml`, `.xml`, compressed `.mxl`) directly. The file is read in your browser and converted to MIDI on the spot, so nothing is uploaded. Compared with a MIDI exported by MuseScore, each voice keeps **its own lyrics**, the tempo and any pickup measure come from the score, voices sharing a staff become separate parts, and repeats are played out (verse 2 is used on the second time through). Grace notes are left out. First and second endings, jumps and codas are followed in MusicXML but not in MuseScore files; export those as MusicXML.

### Getting a MIDI file from MuseScore

Open the score in MuseScore and choose **File, Export, MIDI**. Each voice part becomes its own track, named after the part, with repeats and tempo changes already played out. Songs you load are kept in the browser on that device (nothing is uploaded), so you load each file once per device.

### Exercises

Switch to **Exercises** at the top of the page (the **Songs** side is for MIDI files and parts; each side shows only its own controls, and switching back returns to the song you had open). Choose a warm-up, then press **Start exercise**. The note length (Single note) and the lowest and highest note are under **Settings**, which shows them only on the Exercises side. Three are built in: **Single note**, **Scales** (five notes, or a full octave) and **Intervals** (Do-Mi-Sol chord notes, or leaps back to Do). Single note has two modes. With the guide tone playing along, you sing each note for 5, 8 or 12 seconds while the line settles on the bar. With "Listen first, sing from memory", the app plays a note for four seconds, waits a beat, and you sing it back and hold it; the notes stay hidden until they start, and after each answer it says where you landed (first try and end of the note, in semitones). The notes wander through your range, a different sequence each time, small steps first. Use headphones in the memory mode so the microphone does not hear the call. Scales and Intervals start in the middle of your range, climb in whole tones, descend, and return, so every note stays within the limits you set. Loading a song sets the range to your part. The syllables (Do Re Mi) show under the grid, and the speed control slows an exercise down.

### Scores and progress

Play an exercise or a song from the start to the end and the app scores the run. The headline is **notes found**: a note counts as found if you were within the level's tolerance for at least half of it, judged against the note you should be singing at that moment (never a neighbouring one; the first moment of each note is forgiven while you settle). The tolerance is a level you choose under Settings, **Scoring level**: within 2 semitones, within 1 semitone, within 50 cents, within 25 cents, within 15 cents. Start wide; when you find at least 85% of the notes, the result card offers the next level.

The result card also says how far you typically were from the note, whether you were mostly low or high (and by how much on the missed notes), which notes were hardest, and the change since your last run. To score a run you stop early, pause and press **Score this run**: only the notes already finished count. Seeking within a run cancels it.

Open **Progress** to see every scored run as a chart for one song (in Songs) or one exercise (in Exercises), each side listing only its own: typical distance from the note (semitones, lower is better), notes found (%), too low or too high, or steadiness inside a note. The thick line is the average of your last five runs, and tapping a point shows that run. Each run stores its result at every level, so changing the level afterwards re-reads the older runs. Runs are kept in this browser only. Runs of an exercise at different ranges or speeds share one chart.

### Lyrics

If the MIDI file contains lyric events, the words scroll under the grid with the notes. MuseScore 4 writes them when you export; older MuseScore versions do not. A file without lyrics simply shows none. If your part's track has no lyrics, the first track that has some is used.

The lyrics' word breaks follow the file: a trailing hyphen means the word goes on, and in files with no hyphens a trailing space marks the end of a word. If the lyrics seem to belong to another voice (less than 80% of them start on a note of your part, or they come from another track), the app says so under the part name and under the lyrics. MuseScore sometimes writes one voice's lyrics into another voice's MIDI file; export the full score to check.

If a word break is wrong (a hyphen between two different words, or a missing one), press **Fix lyrics** under the lyrics. Every syllable then shows a hyphen (joined to the next) or a space; tap one to flip it. To correct a spelling, press **Switch to spelling**, tap the syllable, type the right text and press Enter (Escape cancels). Both kinds of fix are kept with the song on this device.

### Controls

| Control | What it does |
|---|---|
| Play, Pause, Restart | Starts from the bar before your first entrance. The slider reaches any other point. |
| Speed | 50% to 100%, for learning difficult passages. The guide tone keeps its pitch. |
| Part | Which track is yours. The others can be heard as a backing, quieter. |
| Count-in | One bar of clicks before playback starts. |
| Note names | Letters (C D E) or fixed-do solfège (Do Re Mi), everywhere in the app. Do is always C, and octave numbers follow the usual scientific numbering, so middle C is Do4. |
| Show octave number | On by default (Mi3). Turn it off to show just the name (Mi) on the plot, the note bars and the big readout. Voice ranges and the exercise range pickers always keep the number. Synced between devices. |
| Highlight the staff lines of | No clef, bass clef (clé de fa) or treble clef (clé de sol). The note grid and note names stay as they are; the choice only highlights the five staff lines of that clef (and their note names) in a muted tint of your accent colour. There is no clef symbol, to save width. Every other note is a quieter line: naturals solid, sharps and flats dotted. |
| Focus mode | The corner button on the plot hides everything except the plot, lyrics and Play controls (the Speed, loop and speed-up options are hidden too, but a loop that is on keeps running). The Start listening button sits next to Play whenever a score is loaded, so it stays in focus mode (and goes full screen where supported). Press Esc or the button again to leave. |
| Show lyrics | One line under the grid: the syllables slide past so the current one stays at the same spot, with a few syllables ahead. The syllable being sung fills with colour in step with its note, sung ones dim, and the next one is underlined. A small ⚠ Check lyrics chip appears next to Fix lyrics when the lyrics may belong to another voice; tap it for details. |
| Lyrics under the notes | Also draws each syllable under its note, scrolling with the grid. Off by default because syllables get cut off when notes are short. |
| Octave | "Any octave counts" accepts your note an octave above or below the target. "Exact octave" does not. |
| Tempo | Sets the song's tempo as a percentage of the file's, from 25% to 400%. Use it when a file lost its tempo marking and plays too slowly or quickly: the note under the field shows the resulting speed. Saved with the song. The Speed control still slows playback further. |
| Pickup beats | Sets bar 1 after a pickup measure, so bar numbers match your score. MIDI does not store pickups. |
| Voice range | "Fit to score" frames your part. Other choices frame a voice range, and "Follow me" tracks your voice. |
| Sensitivity | The level below which the microphone is ignored. Raise it to catch quiet singing, lower it if noise shows up. |
| Set from room noise | Listens to the room for two seconds and sets the lowest threshold that ignores it. Do this in a quiet moment. |
| Boost quiet microphones | Turns on the phone's automatic gain. Helps with very quiet input, but can raise room noise between notes. |

Pause on a note and sing: the readout shows the cents from that note, so you can check one note at a time.

Notes are shown as sounding pitch. Use headphones with the guide tone, otherwise the microphone hears it too.

## Android app

Pitch can also be built as an Android app (a Capacitor wrapper around the same files). GitHub builds the APK for free; you never need Android Studio.

One-time setup: under the repository's **Settings, Secrets and variables, Actions**, add four secrets. They hold the signing key that all your apps share, so every new APK installs over the previous one:

| Secret | Value |
|---|---|
| `ANDROID_KEYSTORE_BASE64` | the key file, encoded as one line of text |
| `ANDROID_KEYSTORE_PASSWORD` | the key file's password |
| `ANDROID_KEY_ALIAS` | the key's name inside the file |
| `ANDROID_KEY_PASSWORD` | the key's password |

Then open the **Actions** tab, press **Run workflow** on **Build APK**, and download the **pitch-debug-apk** artifact from the finished run. It is a zip with `app-debug.apk` inside. The APK is uploaded only for runs started with **Run workflow**, and is kept for 1 day. Copy it to the phone, open it, allow the install once, and allow the microphone when asked.

Keep the key file out of the repository: this repository is public, and anyone with the key could sign an app that replaces yours. The website is served from the repository root as before; `scripts/prepare_www.sh` copies the files the app needs into `www/` for the build.

## Hosting

The microphone only works on `https://` pages or on `localhost`. With GitHub Pages:

1. Open the repository's **Settings, Pages**.
2. Under **Build and deployment**, choose **Deploy from a branch**, then branch `main` and folder `/ (root)`.
3. The app appears at `https://<your-user>.github.io/pitch-trace/` after a minute.

To run it on your computer instead:

```
python3 -m http.server 8000
```

then open `http://localhost:8000`.

## Files

| File | Purpose |
|---|---|
| `index.html` | Page structure |
| `styles.css` | Styling, light and dark themes |
| `pitch.js` | YIN pitch detection |
| `scoreimport.js` | MusicXML and MuseScore reader that writes a MIDI file (voices, lyrics, repeats, tempo) |
| `midi.js` | MIDI file reader: parts, note times in seconds, bar grid, lyrics |
| `scoring.js` | Scores a run and summarises runs over time |
| `exercises.js` | Builds the training exercises as MIDI for your range |
| `library.js` | Keeps loaded songs in the browser (IndexedDB) |
| `app.js` | Microphone, playback, drawing, settings |
| `manifest.webmanifest` | Makes the page installable |
| `sw.js` | Service worker for offline use |
| `icons/` | App icons |
| `tests/` | Checks for the detector and the MIDI reader |

Run the tests with `node tests/pitch.test.js && node tests/midi.test.js && node tests/exercises.test.js && node tests/scoring.test.js`. Score files (`.mid`, `.mscz`) are listed in `.gitignore`, so they are not committed by accident; keep arrangements you do not own out of a public repository.

## Updating

The service worker fetches fresh files whenever you are online, so a new version appears the next time you open the app. If you rename, add or remove files, update the `CORE` list in `sw.js` and change `CACHE`.

## Known limits

- Bar numbers assume the first bar starts at the beginning of the file unless you set pickup beats.
- Playback pauses when the app goes to the background, because browsers slow down timers there.
- Bluetooth headphones add delay, so your trace can appear a little behind the notes.

## Roadmap

1. Live tuner with scrolling pitch trace (done)
2. Load a MIDI file of your voice part and draw the target notes behind your trace (done)
3. Practice summary after each run (how many notes were in tune, whether you tend flat or sharp), loop a section, and a delay setting for Bluetooth headphones

## Look and feel

The pitch line shades smoothly from green through amber to red as you drift from the note, and the target note glows softly while you are on it. After a scored run, a card shows the score, a row of dots (one per note: filled green found, amber sung but missed, empty not sung; long songs group the notes) and a badge with your best score at the same level. Play is the main button, Start listening is outlined, and Load MIDI is a quiet link.

## Practising a section

Under the position slider (songs only) you can **loop** a range of bars: tick *Loop bars*, choose the first and last bar, and press Play. At the end of the last bar the song jumps straight back to the first, with no count-in, and each pass shows a score ("Pass 3: 72% of the notes found, best 80%"). Loop passes are not stored in your progress history; use *Score this run* for that. Tick *Speed up after a good pass* and the speed climbs one step (50, 60, 70, 85, 100%) after every pass that finds at least 80% of the notes. The guide tone keeps its pitch at every speed.

## Audio delay

Bluetooth headphones and some phones play sound late, which makes your voice look late too. In **Settings**, *Audio delay (ms)* shifts your line back by that amount. *Measure by tapping* plays ten clicks; tap the button on each one and the app sets the delay for you. Taps tend to come a little early, so you may want to add a few milliseconds by hand.

## Sync between devices

Your songs, progress and the main settings can be kept in a private GitHub repository so your phone and computer share them. In **Settings → Sync between devices**, enter the repository (`owner/name`), paste a fine-grained access token that has *Contents: read and write* on that one repository only, and press **Save and sync**. Do the same on every device.

The app syncs when it opens, a few seconds after you finish a run, add, change or remove a song, and when you come back to the tab. Data from the two devices is merged, so practising on both loses nothing: progress entries are combined, the most recently changed copy of a song wins, and removing a song or clearing an item's history on one device carries over to the others. Audio delay, microphone sensitivity, speed and the view window stay per device. The data is one file, `data.json`, in the repository. The token is kept in this browser only; **Turn off** forgets it.

The current lyric syllable is enlarged with a soft glow, the lyric lines fade at the edges and fade in when the line changes. The start screen offers *Load a MIDI file* and *Try an exercise*. The progress chart shades the area under the five-run average and adds a "this week against last week" line. The count-in shows the beats left with a small pulse. **Settings → Accent colour** offers teal, blue, violet and rose (and it syncs between devices). All animation is switched off when the device asks for reduced motion.
