# Crow Media Player

Crow Media Player is a Home Assistant integration and media player card built specifically for **iPhone**. It brings an iPhone-style app, frosted-glass looks, fluid touch animations, deep Music Assistant support, synced lyrics, a queue browser, several rooms playing together, rich info panels for songs, films and TV, a library with podcasts, radio and audiobooks, Listening Recaps, PDF exports, a screensaver, a visualiser and an Apple TV remote, all in a card that feels like a native iPhone app. It works just as well on an iPad, a computer or a wall screen.

Crow Media Player is about **discovery** as much as playback. Info panels, Made for You mixes, recommendations, artist radio, similar songs, films and shows, AI search, Ask and Trivia, charts, and your own Music Recap and Video Recap all help you find your next favourite song, album, TV show or film, not just control what's already playing.

The integration runs alongside the card on your Home Assistant server. It keeps everyone's pins, history and settings in Home Assistant, records what the house listens to even when no dashboard is open, runs the sleep timer and wake-up alarms, makes the mixes, fetches outside services for the card, and adds sensors and actions for your automations.

> **One download installs both.** The card is bundled inside the integration and loaded into your dashboards automatically, so there's no separate resource to add.

> **Music Assistant** is needed for the library, the queue, Vibe, AI Artist Radio, Made for You mixes, Play a Mood and several rooms playing together. See [Music Assistant](#music-assistant) below.

> **Music Assistant Queue Actions** is recommended. With it the card uses Music Assistant's own queue, Radio Mode, playlists, audio quality and resume. See [Queue Actions](#queue-actions-recommended) below.

> **AI features are optional and off by default.** Turn on **Enable AI Features** in the editor's **AI** section to unlock them (see [AI features setup](#ai-features-setup-optional)). With AI off, songs use **Discogs**, films and TV use **TMDB**, **TVmaze** and **Wikipedia**, and everything else works as normal.

[![Marketplace](https://img.shields.io/badge/Marketplace-Custom-orange)](https://hacs.xyz/docs/marketplace/)
[![Home Assistant](https://img.shields.io/badge/Home%20Assistant-2025.8+-blue)](https://www.home-assistant.io/)

If you enjoy Crow Media Player, you can support its development:

[![Buy Me a Coffee](https://img.buymeacoffee.com/button-api/?text=Buy%20Me%20a%20Coffee&emoji=&slug=jamesmcginnis&button_colour=FFDD00&font_colour=000000&font_family=Inter&outline_colour=000000&coffee_colour=ffffff)](https://buymeacoffee.com/jamesmcginnis)

**Step 1: Add the repository to the Marketplace**

[![Open your Home Assistant instance and add this repository to the Marketplace.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=jamesmcginnis&repository=crow-media-player&category=integration)

**Step 2: After downloading and restarting, add the integration**

[![Open your Home Assistant instance and start setting up Crow Media Player.](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=crow_media_player)

**Step 3: Add the card to a dashboard**

[![Open your Home Assistant instance and show your dashboards.](https://my.home-assistant.io/badges/lovelace_dashboards.svg)](https://my.home-assistant.io/redirect/lovelace_dashboards/)

Open a dashboard, click **Edit** → **+ Add Card** and search for **Crow Media Player**.

---

## Contents

- [Installation](#installation)
- [Music Assistant](#music-assistant): [installing it](#installing-music-assistant), [Queue Actions](#queue-actions-recommended), [what Queue Actions adds](#what-queue-actions-adds)
- [AI features setup](#ai-features-setup-optional)
- [What the integration adds](#what-the-integration-adds): [Made for You mixes](#made-for-you-mixes), [backups](#backups), [health](#health), [Assist](#assist), [automations](#automations), [the Crow projects](#the-crow-projects)
- [The app](#the-app): [Now Playing](#now-playing), [under the player](#under-the-player), [Speakers](#speakers), [the navigation bar](#the-navigation-bar), [the middle button](#the-middle-button-), [speakers outside Music Assistant](#speakers-outside-music-assistant), [Apple TV](#music-from-an-apple-tv), [every size](#every-size)
- [Full screen](#full-screen): [the full-screen remote](#the-full-screen-remote), [backgrounds](#backgrounds), [battery](#light-on-the-battery)
- [Sensors](#sensors) and [Actions](#actions)
- [The card](#the-card): [the player](#the-player), [favourites](#favourites), [save as playlist](#save-as-playlist), [keyboard shortcuts](#keyboard-shortcuts), [search](#search), [quick menu](#quick-menu-), [visualiser](#visualiser), [screensaver](#screensaver), [skins](#skins), [lyrics](#synced-lyrics), [info panels](#info-panels), [TMDB](#movies--tv-tmdb), [AI off](#when-ai-is-off-or-cant-help), [Discover](#discover-the-library), [pins](#pins), [Vibe](#vibe), [the queue](#the-queue), [several rooms](#several-rooms-at-once), [play on this device](#play-on-this-device), [recaps](#music-recap-and-video-recap), [Play Time](#play-time), [sharing](#sharing), [PDFs](#export-to-pdf), [Announce](#announce-and-send-message), [Apple TV remote](#apple-tv-remote), [TV sound](#tv-sound), [Keep in Home Assistant](#keep-in-home-assistant)
- [Visual editor](#visual-editor) and [Quick start](#quick-start)
- [Health Check and reporting a problem](#health-check-and-reporting-a-problem)
- [Troubleshooting](#troubleshooting)
- [Requirements](#requirements), [Credits](#credits--acknowledgements), [License](#license), [Support](#support)

---

## Installation

### Via the Marketplace (Recommended)

1. Click the **Add to Marketplace** button above, or in Home Assistant open **Settings → Marketplace** and add a custom repository
2. Add `https://github.com/jamesmcginnis/crow-media-player` as an **Integration** repository
3. Search the Marketplace for **Crow Media Player** and install it
4. **Restart Home Assistant**
5. Click the **Add Integration** button above, or go to **Settings → Devices & Services → + Add Integration** and search for **Crow Media Player**
6. Click **Submit**. Choose **Configure** on the integration afterwards for speakers, keys and notifications (all optional)
7. Hard-refresh your browser (Cmd+Shift+R on Mac) or close and reopen the Home Assistant app on your iPhone
8. Edit a dashboard, click **+ Add Card** and search for **Crow Media Player**

### Manual

1. Download the latest version from [Releases](https://github.com/jamesmcginnis/crow-media-player/releases/latest) (or **Code → Download ZIP** on this page)
2. Copy the `custom_components/crow_media_player` folder into `/config/custom_components/` on your Home Assistant instance
3. Restart Home Assistant and add the integration as above

### The card on its own

The card also works without the integration, keeping everything on each device. Add it from **+ Add Card** → **Crow Media Player**, then choose your speakers and settings in its visual editor (or in YAML, see [Quick start](#quick-start)).

---

## Music Assistant

**Music Assistant** is needed for the library, the queue, Vibe, AI Artist Radio, Made for You mixes, Play a Mood and several rooms playing together. Films, TV, radio, podcasts, audiobooks and the Apple TV remote work without it.

### Installing Music Assistant

The easiest way to run Music Assistant is as a Home Assistant **App** (formerly called an add-on), from the built-in App store on Home Assistant OS.

1. In Home Assistant, go to **Settings → Apps**
2. Click **Install app** and search for **Music Assistant**
3. Select it, click **Install**, then start it once it's installed
4. Go to **Settings → Devices & Services → + Add Integration**, search for **Music Assistant** and follow the setup to connect it to the running app
5. Open Music Assistant's web interface (from the app's page or the integration) and add your music providers (Apple Music, Spotify, Tidal, YouTube Music, a local library…) and players (HomePod, Sonos, AirPlay, Chromecast…)
6. Music Assistant's players appear in Home Assistant as `media_player.mass_*` entities. Add them to the card in its visual editor (or under `ma_entities` in YAML)

> **Apple Music is the preferred provider.** Connect a streaming provider rather than relying on a local library alone. **Apple Music** is the recommended choice for this card, giving the most reliable catalogue, details and artwork matches. Spotify, YouTube Music, Tidal and others work too. Made for You mixes, Vibe, AI Artist Radio, Similar Songs and the charts all suggest music that has to be playable through Music Assistant, so a streaming provider gives them a whole catalogue to draw from instead of just what you already have.

GitHub: [github.com/music-assistant](https://github.com/music-assistant) · Documentation: [music-assistant.io](https://music-assistant.io)

### Queue Actions (Recommended)

[**Music Assistant Queue Actions**](https://github.com/droans/mass_queue) (`mass_queue`) lets the card use Music Assistant's own queue features. Without it, everything still works as before.

1. Open the **Marketplace** in Home Assistant → **⋮** → **Custom repositories**
2. Add `https://github.com/droans/mass_queue` as an **Integration** repository, then close
3. Search for **Music Assistant Queue Actions** and click **Download**
4. Restart Home Assistant. The card finds it by itself; there's nothing else to set up

Repository: [github.com/droans/mass_queue](https://github.com/droans/mass_queue)

### What Queue Actions adds

- **The whole queue**: the Queue panel and Up Next read Music Assistant's queue directly, a page at a time as you scroll, with Music Assistant's own record of which song is playing. There's no limit on how much of a long queue you can see, and the panel always matches Music Assistant
- **Play Now in the queue**: plays the song from where it is, without moving it or adding a second copy
- **Radio Mode**: Music Assistant's own "Don't stop the music" setting for each speaker. When the queue runs out, Music Assistant carries on with similar songs, and nothing restarts. It's the same setting the Music Assistant app shows. If Radio Mode was already on in the card, it's switched on for each Music Assistant speaker the first time the card sees it
- **Reordering**: each song you drag goes straight to its new place with Music Assistant's own move. A song that's already loading to play next can't be moved, and the card says so
- **Announcements**: on a Music Assistant speaker, Music Assistant plays the announcement itself, pausing the music and restoring it the moment the announcement ends. This needs a Home Assistant whose Music Assistant announcement action can speak a message, and a text-to-speech entity (`tts.speak`); other speakers, and older Home Assistant versions, are announced as before
- **Artwork**: Music Assistant's own covers come first. For the song playing, every song in the queue and everything in the library that has one, the card uses it as it is and doesn't search anywhere else. A cover is only looked up when Music Assistant has none or its picture fails to load, and Music Assistant's search is asked before iTunes. Speakers Music Assistant doesn't run, films and TV, artist photos and station logos still use their own sources
- **Lyrics**: for the song on a Music Assistant speaker, the card asks Music Assistant for its lyrics on demand, as Music Assistant's own Now Playing screen does: the lyrics stored with the song, the song's own source, then Music Assistant's lyrics providers in turn (LRCLIB, and Genius if you've added it)
  - Music Assistant and the LRCLIB lyrics site are asked side by side. Timed lyrics from LRCLIB are used straight away; otherwise the card waits for Music Assistant (up to 12 seconds, then carries on listening and shows them as soon as they arrive), using its timed lyrics first and then untimed lyrics from either
  - Adding **Genius Lyrics** under Metadata providers in Music Assistant gives a second source for when LRCLIB has nothing or is down
  - Music Assistant limits its own LRCLIB lookups to one every 30 seconds and retries them while LRCLIB is struggling, so its Genius fallback can take minutes. As the card asks LRCLIB itself, switching Music Assistant's LRCLIB provider off makes the fallback answer in seconds (Music Assistant's own Now Playing screen then shows Genius's untimed lyrics)
- **Recently Played**: lists what Music Assistant played, in the order it was played
- **Colours**: when the browser isn't allowed to read a cover's colours, the lyrics glow, the visualiser and the Lava Lamp screensaver use Music Assistant's colours for that cover instead of plain defaults (needs a recent Music Assistant)
- **Pinned queues as playlists**: **Pin Queue** also saves the queue as a playlist in Music Assistant, so it's in the Music Assistant app and plays exactly the same songs. A queue pinned before can be saved from its menu (**Save to Music Assistant**); each song is found by its title and artist
- **Audio quality**: Lossless, Hi-Res Lossless or the lossy format, in the info panel and the Audio quality sensor
- **Favourites** and **Save as Playlist** work through Queue Actions when the integration isn't installed

---

## AI Features Setup (Optional)

AI features are **off by default**, and the card works fully without them. Turning them on unlocks AI Info, Ask, Meaning, Story, Trivia, Mood Match, Spot It, AI Search, Recommendations, AI Artist Radio, Add Similar Songs, Add Songs from Same Year / Genre, Find Soundtrack, Translate Lyrics, Recap summaries, the AI mixes, Play a Mood, and Improve for Announce and Send Message.

### Step 1: Add an AI to Home Assistant

1. Go to **Settings → Devices & Services → + Add Integration**
2. Add the AI service you'd like to use and follow its setup (most need an API key from the service's own website)
3. Check it gives you an **AI Task** entity and a **conversation agent** (they're listed on the integration's page)

> Home Assistant's built-in Assist agent can't answer AI questions: it only controls your home.

### Step 2: Choose Home Assistant's AI Task

Go to **Settings → System → General → AI suggestions** and choose the AI Task to use. With the integration, the card's AI requests go through this AI Task. An AI Task answers just the question, with no access to your home, so it doesn't reply to a question about a song with a refusal, or a question back, the way a chat assistant set up to control the home can. If there's only one AI Task, it's used without choosing.

### Step 3: Turn on AI in the card

1. Open the card's visual editor and go to **AI**
2. Turn on **Enable AI Features**
3. Choose your **AI Agent**. It answers when there's no AI Task, or the AI Task can't answer, and always for a card used without the integration
4. Under **AI Features**, switch off any features you don't want, to save quota

### Step 4: Check it works

Tap **Test AI** in the editor's **Caches, Data & Support** section. It asks the AI one tiny question and shows whether it answered, and how quickly.

### Quota and caching

- **Answers are kept**: song info, bios, recommendations, search and panel results are cached, so repeat lookups don't ask the AI again. Recap summaries are the exception, written fresh each time
- **Shared by the house**: with the integration, answers that can be reused (a song, an album, a film) are kept for a week and shared, so the same question is only asked once for the whole house
- **Free tiers**: limits vary by service and model, and change over time, so check your AI service's own dashboard. If you see a quota message, it usually resets the next day
- **When the AI struggles**: the card pauses the AI and uses the free sources instead (see [When AI is off or can't help](#when-ai-is-off-or-cant-help))

> **Recommended:** set **Try First** to **Discogs with AI Extras** for songs and **TMDB with AI Extras** for films and TV (in the editor's **Info Panels** section). You get the accuracy of Discogs's and TMDB's own records with the AI's extras on top, and it uses less quota.

---

## What the Integration Adds

- **Everyone's data in Home Assistant**: pins, starred stations, saved queues, pinned recaps, lyrics, AI answers and the rest are kept for each person, so they follow you from your phone to your tablet to your computer. The editor's **Keep in Home Assistant** switches are on by default with the integration; switch one off to keep that kind of thing on the device only (see [Keep in Home Assistant](#keep-in-home-assistant))
- **Listening Recap that never misses a song**: Home Assistant records what plays on your speakers itself, so music played from the Music Assistant app, a voice assistant, an automation or a phone with every screen off still counts in Music History and Listening Recaps
  - A play counts after 30 seconds, and the same song seen by the card isn't counted twice
  - Choose which speakers count in the editor (**Music Assistant** → **Listening Recap**) or **Configure** (all of them by default, plus every speaker on a Crow Media Player card)
- **A sleep timer that keeps going**: the sleep timer runs in Home Assistant, so it still turns the volume down gently and pauses with the dashboard closed and the phone locked. The card shows it counting down on every screen
- **Wake-up alarms**: quick menu → **Alarm** sets an alarm on a speaker. At the time, it starts quietly with what's playing now (or whatever played last) and gets louder over a minute. Alarms repeat on the days you choose, can be switched off, tried out and deleted, and run with every screen off
- **Outside services fetched by Home Assistant**: lookups for artwork, charts, podcasts, lyrics, films and TV go through your Home Assistant server instead of public relay websites
  - Answers are cached, so the same lookup isn't made twice
  - A site that's overloaded or slow is asked again a couple of times; if Home Assistant still can't get an answer, the device asks the site itself
  - Lyrics are kept on disk, so they survive a restart, and while LRCLIB is down any song that's had lyrics before still gets them
  - Add your **TMDB key** and **Discogs token** in the editor (**Info Panels**) or **Configure**, and they're used for every card in the house without ever being sent to a phone. Configure links straight to the pages where you get each one (Discogs only answers searches with a token, so album details need one)
  - With the integration, the editor's TMDB box gives way to a link to these settings, and a card that still has its own key gets a **Move to Integration** button that moves it there and takes it out of the dashboard
- **AI through Home Assistant**: the card's AI requests go through Home Assistant's **AI Task** (see [AI features setup](#ai-features-setup-optional)), the same way Crow Messenger's AI works. With no AI Task, or one that can't answer, the agent chosen in the card answers instead. The editor's Test AI goes the same way
- **Made for You mixes**: playlists made from what the house listens to (see [Made for You mixes](#made-for-you-mixes))
- **Resume**: when a speaker stops part-way through something (paused, turned off, or lost in a power cut), the integration remembers what it was, where it got to and how loud it was
  - Once the speaker has stopped, **Resume** shows in the quick menu, and the `resume` action does the same for automations: it plays it again from where it stopped, at the same volume
  - On a Music Assistant speaker whose queue is still on that item, Resume uses Music Assistant's own resume (the same queue and place, fading back in)
  - Once something else has played for half a minute, there's nothing left to resume. A song that simply finished isn't kept
- **Play Time**: Home Assistant counts how long each Apple TV, HomePod and AirPlay speaker plays (everything its Apple TV integration adds), laid out like an iPhone's Screen Time (see [Play Time](#play-time))
  - Only time spent playing counts, not time on the Home screen or in a menu, and it's counted with every dashboard closed
  - On its first run it fills in the days Home Assistant's own history still holds (usually the last 10). A year is kept
- **New episodes and new releases**: twice a day, the integration checks every podcast someone has pinned for new episodes, and the artists the house plays most for new albums and singles, and can send a notification to the phones you choose

### Made for You mixes

Playlists made by Home Assistant from what the house listens to. Each song appears once, even when it's listed twice under slightly different names ("Aerosmith & YUNGBLUD" and "Aerosmith, YUNGBLUD") or with a version such as "(2025 Mix)".

| Mix | What's in it |
|---|---|
| **Most Played** | The most played songs of the last 30 days |
| **Daily Mixes** | The artists the house plays in the same sittings, grouped into up to three mixes, each named after its genre from Deezer (**Rock Mix**, **Hip-Hop Mix**, a second group of the same genre is **More Rock**) or after its main artist (**Queen & Friends**) when the genre can't be found. Made fresh every morning |
| **Room mixes** | The songs played most in each room over the last two months, for up to six rooms. Speakers in the same Home Assistant area count as one room |
| **Time of Day** | Morning, Afternoon and Evening mixes, named after what's played then (**Morning Rock**), made every morning, with the one for the time of day shown first |
| **Weekend Mix** | What's played on Saturdays and Sundays, the songs played mostly at weekends first |
| **Fresh Finds** | Songs first played in the last 30 days, once there's more than 40 days of history |
| **Artist Spotlight** | The month's most played artist: the songs the house plays, plus some it hasn't heard yet, from Music Assistant |
| **Your Month in Music** | Made on the 1st |
| **Forgotten Favourites** | Songs the house loved a while ago but hasn't played lately |
| **New for You** (AI) | New-to-you music from the house's taste |
| **Mood mixes** (AI) | Sunday Morning, Focus, Dinner Party, Workout, Chill Evening, Road Trip and more |

- **Where they are**: as large artwork tiles under **Your Mixes** at the top of the Discover page, in **Made for You**, or both (**Show Your Mixes** in the editor, or `mixes_shelf: discover`, `made_for_you` or `both`)
- **Only playable songs**: every song is checked against Music Assistant, so only songs it can play are kept
- **When they're made**: again each week, on the day you choose in the editor (**Discover**, under Made for You Mixes) or **Configure**, where you also pick which mixes to make and the AI that chooses them. The new history mixes are switched on automatically, even if you chose your mixes in Configure before. The notification is under **Music Assistant** → **Notifications**
- **Playing a mix**: open it to play it, shuffle it, play it next or add it to the queue, or tap a song to play the mix from there. Hold a song (or swipe it) for the same menu as any other song. Hold a mix on the shelf to play, shuffle, play next or add it without opening it
- **The shelf drifts**: with more mixes than fit across, the shelf drifts slowly along by itself and goes round and round, as the photos at the top of Crow Food's Kitchen page do
  - Swipe it to move it (a flick carries on and slows down); it waits a few seconds after you let go before drifting again
  - A trackpad or wheel moves it on a computer, and it stays still with Reduce Motion on
  - Switch it off with **Scroll Your Mixes** in the editor (Discover, under Show Your Mixes; `mixes_scroll: false`), and the shelf just scrolls with a swipe
- Mixes need Music Assistant. Home Assistant can't add playlists to Music Assistant, so they're kept by the integration

### Backups

- **Every night** just after midnight, the integration backs up everyone's pins, playlists, settings and listening history, and the household's alarms, sleep timers, resume points and Play Time, to `/config/crow_media_player/backups`, so they're in Home Assistant's own backups too
- **How many**: the last 7 to start with; 3, 7, 14 or 30
- **Managing them**: in the editor under **Caches, Data & Support** → **Backups** (or **Configure** → **Backups**), administrators can switch the nightly backup off, choose how many to keep, **Back up now**, or **Restore** one. A copy of how things are first is kept, so a restore can be undone

### Health

- **Every six hours** Home Assistant checks the speakers on the cards, Music Assistant, the lyrics and artwork services, AI Task and the backups
- **binary_sensor.crow_media_player_problem** turns on when something stops working; its attributes say what
- **The latest check** shows in the editor (**Caches, Data & Support** → **Home Assistant's Checks**, with **Check Now**) or **Configure** → **Health and Assist**, where **Assist Phrases** is switched on or off too

### Assist

Quick phrases for Home Assistant's voice assistant, with no AI needed (on to start with; **Assist phrases** in **Configure** → **Health and Assist**):

- "Play Kitchen Evenings in the kitchen" (a pin, playlist or station by its name, or anything Music Assistant finds)
- "What's playing in the living room?"
- "Favourite this song"
- "Turn it up in the kitchen" / "Make it quieter"
- "Pause the music in the bedroom" / "Pause everywhere"

### Automations

- **event.crow_media_*speaker*** for each speaker: Started, Paused, Stopped, Song played (once it's played long enough to count for Listening Recap), Sleep timer ended and Alarm
- **event.crow_media_household** for the household: Favourite added and Backup made
- In an automation, choose **Entity → Event** as the trigger. See also [Sensors](#sensors) and [Actions](#actions)

### The Crow projects

- **Home button**: Crow Media Player is on every Crow card's Home button (hold Home for the Crow apps sheet; in the App, the hold only opens the sheet when another Crow project is installed), as **Media**, which opens Rooms on Speakers
- **Shared code**: it shares the other Crow projects' code for the sheet, messages and questions, served once at `/crow_shared/crow-shared.js` by whichever Crow integration has the newest copy
- **Crow Homescreen**: its Now Playing widget can ask the integration what's playing (`crow_media_player/now_playing`)

---

## The App

New cards look and work like an iPhone app (**Layout: App** in the editor). Cards set up before keep the **Standard** mini and standard players, and offer the app once on each device ("Try the new app layout?"). Choose **App** or **Standard** under **Layout** in the editor at any time.

### Now Playing

The main screen: the artwork large over a background made from its colours, and under it:

- **The title** with its heart (Music Assistant favourites)
- **The progress bar** in the accent colour. Between the times under it is the room it's playing in ("Bathroom", or "Bathroom + Kitchen" when grouped), as a small tinted button with a speaker icon; tap it to open Speakers
- **One row of controls**: Shuffle, Previous, Play, Next, Repeat and **Up Next** (Up Next steps out of the row when it's a button on the bar), in the **Player Icon Theme** chosen in the editor (Robot to start with)
- **The volume** with its percentage
- **Sleep timer**: a running timer shows at the top left with the time left
- **The artwork**: tap it for the info screen, double-tap it to pin the song (or favourite it), swipe it to skip, or hold it for the lyrics (with Translate Lyrics in the ⋯ menu)
- **Audiobooks**: the strip under the player shows the chapter ("Chapter 3 of 12"); tap it to show the chapters where the artwork is, and tap one to play it
- **How it's playing**: on a Music Assistant speaker, a pill at the bottom right of the artwork says **Music Assistant**, or **AirPlay** in amber when it's playing straight from the speaker (AirPlay or Apple Music on a HomePod)
  - A tap on **Music Assistant** opens Speakers (to add speakers or move the music)
  - A tap on **AirPlay** explains, and offers **Continue in Music Assistant**, which finds the song and plays it on that speaker through Music Assistant, so queueing and adding speakers work
  - A speaker outside Music Assistant gets a grey pill with its integration's name (see [Speakers outside Music Assistant](#speakers-outside-music-assistant))
- **The editor's settings it follows**: Visualiser (Start Automatically, or Visualiser in the ⋯ menu; it takes the artwork's place, tap it for the artwork), Volume HUD, Ambient Glow, Favourite Button, Show Volume Percentage, Scrolling Text, Apple TV Keyboard Panel, Artwork Crossfade, Remote Liquid Glass, Double-Tap Artwork, Title and Artist Colours (left at white, the app keeps its own), Controls Theme (any preset but Classic colours the controls and the progress bar), Theme (Light, or Auto with Home Assistant in light mode, turns the app light: a pale wash of the artwork, dark text and white glass; OLED Background keeps it black) and Media Type Pill (LIVE, PODCAST or AUDIOBOOK at the top left of the artwork; tap it for the station, the podcast or the book)
- **Asking first**: anything that changes what's playing in another room asks first, in the card's own popup: Add, Join, Listen Here, a room's Add to, and Move. The round buttons that put songs in the queue say **Queue**, **Queue All** and **Queue Album** (Add only ever means speakers), and they ask first too, naming the song or album and the speaker

### Under the player

On a phone the player stays at the top, lined up with the artwork. The space under it (on a computer or a tablet on its side, under the lyrics beside the player) suits what's playing, and scrolls when there's more than fits. A tap plays straight away, without opening the Library.

- **Up Next**: the next song as a flat row. Tap it for the song's info (with **Play Now**), or hold or swipe it for the same menu as a song under **Later**. For a speaker whose queue Queue Actions can't read, the hold menu is the song's own, with **Open Up Next** for the queue. It's left out on a phone too short for it
- **Playing Elsewhere** (always first, at the very top): one row for each room playing something of its own, saying what it is (Song, Station, or for a TV the app, such as YouTube, or Film or TV show with its app), with paused ones after them under **Paused Elsewhere**
  - A tap switches the player to that room; its info is **Show Info** in the hold menu
  - Its **Add** adds this speaker to that room, after asking
  - Hold a room for **Listen Here** (join it), **Show Info** and the song's or station's own menu
  - A speaker that's an Apple TV's sound isn't listed, as the TV is the same thing (see [TV sound](#tv-sound))
- **Nothing playing**: Playing Elsewhere, then **Recently played here** (the last 15 songs and stations played on this speaker, newest first, with when; kept on this device). A tap on a recent song or station opens its info
- **A song with something after it**: the rest of the queue under **Later** (tap a song for its info, where **Play Now** plays it)
- **A song with nothing after it**: every song on its album under **From the album**, with their lengths
  - From Music Assistant, or Discogs' tracklist for a speaker that isn't on Music Assistant
  - If your library's copy of the album only has some of its songs, or the speaker spells the artist differently, the card tries the album's other copies in Music Assistant, and asks Discogs again if it was busy
  - Nothing more for a single
- **The radio**: your **Pinned stations**, then the stations in Music Assistant's **Library**, with the one playing marked **Playing**. They change as soon as you pin or unpin a station. Tap one for its info, where **Play** switches to it. A station started somewhere else, or moved here from another room, is recognised by its stream, so its logo and name show even when the speaker only says "thisisthecoast_backup"
- **A podcast**: its show notes
- **An audiobook**: the sleep timer and the book's chapters (tap one to play it)
- **A film**: **About this film**
- **A show**: **About this episode** (or **About this show** when the app doesn't say which episode: its summary, years, seasons and cast), then a season's episodes with arrows to change season, the one on marked **Watching**. Tap an episode for its summary (the card can't make a streaming app start a particular episode)
- **Holding a row** (or right-clicking it on a computer) gives its menu, the same as in the Library:
  - A song: Play Now, Play Next, Add to Queue, Pin, Favourites, AI Artist Radio and Share (a song under **Later** has the Up Next menu, with Move to Top and Remove from Queue)
  - A station: Play Now, Pin Station, Favourites, Share and More Info
  - A chapter: Play Chapter, Play From Here, Add to Queue, Pin Audiobook, About the Book and Share
  - A podcast's show notes, and a podcast or audiobook in **Recently played here**: the podcast's or book's own menu
- **Marked Playing**: the song or chapter playing is marked **Playing** (the exact version, when an album has more than one, such as a demo and a remix) and scrolled into view
- **Lyrics**: on an iPad or a computer the synced lyrics scroll beside the player; on a phone they're a tap away

### Speakers

Open it with the bar's **Speakers** button.

- **Listening on**: the speaker the card plays on comes first (**Watching on** for an Apple TV or another TV, with a note that speakers can't join a TV), with what it's playing, a chip for each speaker grouped with it (tap one to take it out), **Leave group** and **Add speakers** (the speakers that can join, to pick from)
- **Every other speaker**, sorted as the switch under the title says (remembered on each device):
  - **All** (to start with): **Playing elsewhere**, then **Not playing**
  - **By Room**: each Home Assistant area as a heading in its own colour, rooms with something playing first, marked **Playing** or **Quiet**, with its speakers under it. Speakers that aren't in an area are under **Other Speakers**. Tap a room for its speakers, each with its own volume
- **Add**: beside each speaker that can join. A blue one for a speaker playing something of its own, which asks which way round: **Play Kitchen's music here** (this speaker joins the Kitchen, its own music stops and the card follows the Kitchen) or **Send Bathroom's music to Kitchen** (the Kitchen joins this one). An outlined one for a speaker that isn't playing
- **A tap** on a speaker switches to it. There are no volume sliders: a speaker's volume is in its hold menu
- **Hold a speaker**, or a room's name, for its menu: **Join** it, **Add to** the speaker playing here, **Move** the music here to it (it stops where it was), **Remove**, **Volume** (a slider over the bar) and **Play/Pause**
- **When a speaker doesn't start**: a speaker that joins but doesn't start playing (as AirPlay speakers such as HomePods can in Music Assistant) is sent the song again from where it is, and you're told if it still isn't playing or is muted
- **Leave group** takes the speaker playing here out, and the others carry on with the song
- **Speakers that can't play together**: speakers outside Music Assistant say so, and so does a speaker playing straight from itself (AirPlay from a phone, or Apple Music on a HomePod), which Music Assistant can't share: there's no **+** while it does
- **On an iPad or a computer**: the switch sits beside the title, the speakers stand in columns, and Add speakers is at the right of the Listening on card

### The navigation bar

The bar sits low, in the home bar's space as the iPhone's own tab bars do (22px from the bottom on an iPhone with a home bar, 12px on an iPad, a computer or an older iPhone), leaving more room above it. It has seven buttons: three to the left of the middle button, two to its right, and **⋯** at the end.

- **The five you choose** in the editor (Far Left, Left, Left of Middle, Right of Middle and Right): **Home**, **Library**, **Up Next**, **Speakers**, **Search**, **Lyrics**, **Favourites** (the Library's Favourites), **Radio** (the Library's Radio page, with your pinned stations) and **Music History** (named **History** on the bar)
  - To start with: Home, Library, Up Next, Speakers and Search, or Lyrics in place of Home when no other Crow project is installed, as Home would have nowhere of its own to go
  - Up Next leaves the controls under the artwork while it's on the bar
  - Each has its name under it (**Button Names** in the editor)
- **Glass or Coloured**: **Glass** to start with (a liquid glass capsule floating over the screen, as in iOS: see-through with a soft blur, the page you're on in a glass bubble in the accent colour) or **Coloured** (round coloured buttons, as in Crow Notes and Crow Reminders, ⋯ in grey, sized so the seven fit side by side on a phone), with or without labels
- **Sideways phone**: the same buttons stand down the side as a rail, in the same order from the bottom, with Up Next at the top of the lyrics. Beside the rail, a long fan goes into two columns
- **Badges**: how many speakers are playing once more than one is, this one included (a number on Speakers: grey to start with, or red, or off, with **Speakers Count** in the editor's Navigation Bar; `speakers_badge: red` or `off`), and a dot on More when a sleep timer or alarm is set
- **A second tap** on the page you're on goes back to Now Playing. Library, Speakers and Up Next close with a swipe down from their top, as well as with ✕

| Button | Tap | Hold |
|---|---|---|
| **Home** | [Crow Homescreen](https://github.com/jamesmcginnis/crow-homescreen) when it's installed, or your default dashboard (if the player is already there, Home leaves full screen) | Your other Crow apps |
| **Library** | Opens the Library (same icon as the standard player's library button) | Fans out **Favourites**, **Music History** and its sections (Discover, Playlists, Artists, Albums, Songs, Radio, Podcasts), the one you opened last first. With an Apple TV selected: **Watch History**, **Movies & TV Charts**, Favourites and Discover |
| **Up Next** | Opens the queue | Shuffle the Queue, Clear Upcoming (asks first; the song playing carries on), Save as Playlist, Save Queue and Move to Another Room (then fans out the speakers). For a song, also **Radio Mode · On/Off** and **Load Saved Queue**; for a station, **Next / Previous Pinned Station**; for a podcast, **Queue Next Episode**; for an audiobook, **Queue Rest of Book**; for an Apple TV, **Up Next on TV**. Only what can work is offered |
| **Speakers** | Opens Speakers | Fans out your speakers in Home Assistant area order, each room in its own colour (tap one to play there, or All Speakers) |
| **Search** | Search (AI Search when AI is on) | **More by** the artist playing, **Songs from** its album, **Library Search** (when AI is on), your last five searches to run again, and **Clear Recent Searches** |
| **Middle** | See [the middle button](#the-middle-button-) | Opens its fan straight away, while you're still holding |
| **⋯** | Everything else: **Full Screen** (or **Exit Full Screen**) first, then the library, Vibe, Radio Mode, the AI features, the sleep timer, alarms, recaps, exports, sharing, Announce and the screensaver | |

- **Remember Last Selected Speaker** (on to start with): the card opens on the speaker you used last on that device. Auto Switch still moves to a speaker that starts playing

### The middle button (＋)

A frosted circle like the rest of the bar (in the Coloured look, a circle in the accent colour, with Search in teal and ⋯ in pink). Its name and picture say what its fan is for: **Song** (a music note with a plus), **Station** (a radio tower), **Podcast**, **Book**, **Remote** on an Apple TV, or **Play** (＋) with nothing playing. While its fan is open it shows ✕.

| Playing | The fan |
|---|---|
| **A song** (Music Assistant) | **AI Mixes** (Similar Songs, Same Genre, AI Same Year, AI Same Genre & Year), **This Album**, **Start Radio from This Song** (Music Assistant's own endless mix, no AI needed), **Artist & Album** (Go to Artist, Go to Album), **Add to Playlist** (most used first, with New Playlist… at the end), **Lyrics** and **Share This Song** |
| **A song on another speaker** (AirPlay from a phone, Spotify Connect, an Alexa…, or a Music Assistant speaker playing straight from itself) | **Continue in Music Assistant**, or **Play on Kitchen HomePod** (the Music Assistant speaker picked in the Library's banner), so the mixes and queue work from then on; **Similar Songs** (AI); **Favourite This Song**; **Go to Artist** and **Go to Album**; Lyrics and Share This Song |
| **A radio station** | **Station Info**, **Stations** (My Stations, Browse Stations and Recent Stations), **Pin / Unpin Station**, **Sleep & Alarm** (Sleep Timer and **Wake to This Station**) and, when the station says its genre, **Surprise Me** (a popular station in the same genre). When it says what song is on: **Play This Song**, **AI Similar Songs** and **Favourite This Song** |
| **A podcast** | **Episode Info**, **Play Latest Episode**, **More Episodes**, **My Podcasts**, **Browse Podcasts**, **Similar Podcasts** and **Pin Podcast** (pinned podcasts are checked for new episodes) |
| **An audiobook** | **Book Info**, **Chapters**, **Bookmark This Spot** and **Bookmarks** (kept on this device; Clear Bookmarks at the end), **My Audiobooks**, **Browse Audiobooks**, **More by This Author** and **Pin Book** |
| **An Apple TV** | A tap opens or closes the remote; a hold opens the **full-screen remote**. The first two times the remote opens, a note above the button says so |
| **Nothing** | Dimmed, and a tap does nothing. A **hold** plays something: **Resume**, **Favourites** (shuffled), your **last radio station** and **A Mix for Now** (AI, for the time of day and the room), or straight away the one chosen in **Middle Button When Nothing's Playing** |

- Every fan ends with **Sleep Timer** (for an episode, a chapter or a song, End of This… is one of its choices)
- No fan has more than eight choices, so it never needs two columns: related choices are grouped as one that opens a second fan, and a group with only one choice left switched on shows that choice on its own
- **Middle Button Options** in the editor switches each choice on or off for songs, radio, podcasts, audiobooks and songs on other speakers

### Speakers outside Music Assistant

- **The pill**: a speaker outside Music Assistant (an Alexa, a Sonos, Spotify…) gets a grey pill with its integration's name (**Alexa**, **Sonos**…, or **Not Music Assistant**); a tap explains, and offers **Play on** the Music Assistant speaker picked in the Library's banner (the song found and played there)
- **The Library still works**: a banner across its top (Discover, Search and the AI mixes too) says "Kitchen Echo isn't in Music Assistant. Play on:", with **Bathroom HomePod ▾** under it, and everything played or queued from it goes to that Music Assistant speaker. Tap the button to pick another; the choice is remembered on each device
- **Moving to it**: when that speaker starts playing (within 30 seconds of playing something from the Library, or two minutes of picking it in the banner), the card moves to it. If the first speaker is still playing, the card asks whether to pause it (**Pause Kitchen Echo** or **Keep Playing**). **When Music Plays Elsewhere** in the editor (Player & Controls) changes that: **Ask** (to start with), **Always Pause** or **Keep Playing**
- **No Music Assistant speakers at all**: Queue, Play Next, Add to Queue and the rest say why they can't work and offer **Choose a Speaker** (Speakers), instead of doing nothing
- **Playing straight from a Music Assistant speaker** (AirPlay, Apple Music on a HomePod): Queue, Queue All, Queue Album and Play Next say so, and offer **Play in Music Assistant**: the song, or the songs on the page, played on that speaker through Music Assistant, after which queueing works. The same goes for **Add to Queue**, **Play Next** and **Move to Top** in every long-press menu and swipe, and a hold on **Up Next** offers only **Move to Another Room**, which finds the song in Music Assistant and plays it in the room you pick

### Music from an Apple TV

An **Apple TV** works the same way as a speaker outside Music Assistant, for music only. Its remote and everything else stay as they are.

- **The banner**: the Library and a song's page say "Living Room TV is a TV. Music plays on:" with the speaker to pick
- **The buttons**: Play Now, Queue, Play Next and Queue Album there go to that speaker, and the question before queueing names it
- **The TV carries on**: as you're likely still watching, the TV keeps playing and the card stays on it. Once the speaker starts, a message says **Playing on Kitchen HomePod** with **Go to it**

### Every size

- **Laid out for the space it has**, not the size of the screen: a phone held upright (the player, with the lyrics a tap away), a phone on its side (the artwork beside the controls), an iPad or a computer (the lyrics beside the player)
- **Sections views**: the card takes the full width and the height chosen in **Card Height**
- **Sheets** (Add to Playlist, Rename and the rest) sit in the middle of the screen on an iPad or a computer
- **Mouse or touch**: with a mouse, rows highlight under the pointer; on a touch screen nothing stays highlighted after a tap
- **Links to a page**: add `?crow_app=` to a dashboard's address to open the app on a page: `now`, `library`, `search`, `rooms`, `queue` or `lyrics` (for example `/dashboard-media/0?crow_app=rooms`). The Crow apps sheet uses these
- **Keyboard** (a computer): the [keyboard shortcuts](#keyboard-shortcuts), plus **⌘F** / **Ctrl+F** to search, **O** for Rooms, **N** for Now Playing and **F** for Full Screen. Press **?** for the list

---

## Full Screen

- **Opening it**: the Full Screen button sits beside the resize button in one small capsule in the card's corner (in the compact player too, and in a skin's title bar where it has one), and Full Screen is also first in the ⋯ menu
- **What it is**: the app, with the bar along the bottom, filling the whole screen (a wall tablet, a bedside iPad). On a phone it's the iPhone-style layout; on a tablet, a computer or a wall screen the synced lyrics scroll beside the player, with the line being sung in the middle, and the next song underneath. From the **Standard** layout, leaving full screen goes back to the standard player
- **The artwork**: tap it for the info screen, double-tap it to pin the song (or favourite it), swipe it to skip, or hold it for the lyrics
- **Remembered** on that device (through a refresh) until **⋯ → Exit Full Screen**
- **Open in Full Screen** starts it each time the dashboard opens, for a wall tablet, but never in the card editor or while editing. **Keep Screen Awake** stops the screen going to sleep while it's full screen or the screensaver shows
- **You can always get out**: **⋯ → Exit Full Screen** always works, Escape leaves (after closing any open menu), and the browser closing the layer, editing the dashboard or switching the button off all put the card back

### When there are no lyrics

The space beside the player shows what's known about what's playing instead, without the AI:

- **A song**: the album it's from with its year, label, genre and format (from Discogs) and the audio quality
- **A song on a radio station**: the song with the album it really comes from, and the station. A station doesn't say how far into a song it is, so the lyrics are timed from when the card sees the song start; tuned in partway through a song, the station's details show instead, and the lyrics start with the next song
- **A station on its own**: its tags, country, language and stream
- **A podcast**: the episode with its description from the podcast's feed (or, for one played from Music Assistant, from the iTunes Store's podcast directory)
- **An audiobook**: its chapters, with the one playing highlighted (tap a chapter to play it). For an audiobook played from elsewhere (Music Assistant, another device), the book found on LibriVox by its title, with its description and chapters (named "Book 1, Chapter 2" rather than by their files), or failing that its description, genre and year from the iTunes Store
  - A title that reads like a book's chapter ("The War of the Worlds - Book 1 - Chapter 01") counts as an audiobook
  - Music Assistant's podcasts and audiobooks are recognised even when they aren't tagged as such, an "[unknown]" artist is never shown or looked up, and artwork that won't load is replaced by the podcast's or book's own picture
- **A film or TV show**: its overview, details and main cast from TVmaze, the iTunes Store or TMDB
  - A show: the network, the years it ran, whether it's still running, the seasons, certificate, genre and rating, or the episode itself with its synopsis when the player says which one it is
  - A film: the year, director, certificate, running time, genre and rating
  - Apps such as Apple TV often send only the title, so whether it's a film or a show is worked out from what the player sends, then a match picked in the info screen ("Not this one?"), then TVmaze, with the length as the tie-break
  - Under the title goes the show's network (or "Film" and the year) rather than the app's name, which is already beside the times
- **An app that isn't sharing what's on** (Netflix on an Apple TV): the artwork shows the app's icon, the title is the app with the Apple TV underneath, the progress bar is hidden, and the space beside the player shows the app's icon, the Apple TV and how long it's been playing ("Playing for 42 min"). Apps that do share what's on (the Apple TV app, Disney+ and others) get the film or show's details
- **Nothing playing**: the space is left empty
- **The lyrics service can't be reached**: the song's details show straight away, and the card quietly looks again after 10 seconds, 30 seconds and a minute. The lyrics replace the details as soon as they're found

### The full-screen remote

Opens with a hold on the bar's **Remote** button, or with **⤢** in the top-right corner of the remote's touchpad (beside the player on an iPad or a computer).

- **On a phone** (or a tablet held upright), laid out like the Siri Remote:
  - What's on the TV at the top (tap it for its info) with ✕
  - A big touchpad
  - **Back** and **TV** stacked on the left, a big white **Play/Pause** in the middle and a tall volume rocker (**+** and **−**) on the right
  - **Apps**, **Keys** (the keyboard) and **Sleep** as slim pills along the bottom
- **On an iPad or a computer**: the touchpad fills the left with one line of buttons under it (Back, TV, Apps, Play, Keys and Sleep), and the right has what's on the TV with ✕, its picture, the volume and **Your Apps** (the twelve you open most, with **All Apps** for the rest)
  - With no picture (the TV asleep), the open app's icon or the TV's, with the app's name, **Nothing playing** or **Asleep**, so it never looks like a second touchpad
- **The volume** works the speaker the Apple TV's sound plays on (see [TV sound](#tv-sound)), in 5% steps
- **✕** goes back to the remote as it was, or to the player if it wasn't open
- **The keyboard**: **Keys**, or the Apple TV asking for text (a search, a password), turns the full-screen remote into its keyboard: a text field and **Done** where the header was, and the touchpad under it, so you can type, then swipe to a result and tap to play it without closing anything
  - Everything stays above the phone's keyboard
  - With Live Typing on, the TV follows as you type; Return sends it straight away, and × clears it on the TV too
  - Done goes back to the remote; when the TV stops asking for text, the keyboard goes by itself (unless you opened it with Keys)
- **Apps**: the remote's Apps panel sits straight on full screen's background, with ✕ at the top left and the search capsule beside it

### Backgrounds

- **Animated Background** (off by default, in the editor's Appearance section under Open in Full Screen): the artwork's colours swirl slowly behind full screen while something is playing, like the Apple TV's music background, and settle when it pauses or stops
  - **Animate For**: **Everything** (music, radio, podcasts, audiobooks, films, TV shows and apps), **Music & Audio** (songs, radio, podcasts, audiobooks and video apps such as YouTube) or **Films & TV**
  - An app that only shows its icon, such as Netflix, swirls in the icon's colours (with Everything); only something with no picture at all keeps the plain background
  - It stays still when your device is set to reduce motion
  - In YAML: `fullscreen_animated_bg: true` and `fullscreen_animated_bg_for` (`all`, `music` or `video`)
- **OLED Background** (off by default, in the same place): full screen almost entirely black, with only a faint glow of the artwork's colours, and everything dimmed except the artwork, the title and the line being sung
  - On an OLED screen (most recent iPhones) a black pixel is switched off and uses no power, so the battery lasts longer
  - The animated background isn't used while it's on
  - In YAML: `fullscreen_oled: true`

### Light on the battery

- **Drawn once**: the blurred background holds still and is drawn once, and the progress bar moves without the page being laid out again
- **Lyrics**: only move frame by frame while a line is gliding into place; the current line grows with one short transition. Everything else updates once a second
- **The card underneath** isn't redrawn for every small change while it's hidden (only when the song, play state, shuffle, repeat or volume changes) and catches up when full screen closes. Its visualiser stops, and nothing on it moves
- **Resting**: the animated background rests while the info screen, queue or library covers it, and everything rests while the dashboard is hidden or the screensaver covers full screen
- **Up Next** follows skips straight away, checking Music Assistant's queue again until it has moved on to the song playing. Its artwork is found the same way as the queue's: the queue's own picture, then Music Assistant's copy of it, then the cover from iTunes, with a music note until one loads

---

## Sensors

Household (on the **Crow Media Player (Household)** device):

| Entity | What it shows |
|---|---|
| Music playing | On while music is playing on any speaker |
| Listening time today | Minutes listened today |
| Listening time this week | Minutes listened since Monday |
| Tracks played today | Songs played today |
| Top artist this week | The most played artist since Monday, with the top five as attributes |
| Top track this week | The most played song since Monday |
| Last played | The last song played, with its speaker and time |
| Listening streak | Days in a row with music |
| New podcast episodes | New episodes of pinned podcasts in the last week, listed in attributes |
| New releases | New albums and singles by the house's favourite artists, listed in attributes |
| Rooms playing | How many rooms are playing right now, with the rooms (named from your areas) in attributes |
| Last music | When a song last played anywhere in the house, with the song, speaker and days since |
| Listening by room | The room with the most music today, with the minutes and songs for every room (named from your areas) in attributes |

Per speaker (one device for each speaker):

| Entity | What it shows |
|---|---|
| Sleep timer | Minutes until it pauses (unknown when no timer is set) |
| Next alarm | When the next alarm rings, with its details |
| Radio station | The station playing |
| Queue time left | Minutes left in the Music Assistant queue |
| Now watching | The film or show playing, with season and episode |
| Audiobook progress | How far through the audiobook playing |
| Up next | The next song in the Music Assistant queue, with its artist, album and artwork |
| Song ends at | When the song, episode, chapter or film playing will finish, for automations such as "when this song ends" |
| Audio quality | The format of the song streaming on a Music Assistant speaker, for example FLAC 24-bit 96 kHz, with the codec, sample rate, bit depth, whether it's lossless or hi-res, and the service in attributes (needs Queue Actions) |
| Radio Mode | On while Music Assistant's Radio Mode ("Don't stop the music") is on for the speaker (needs Queue Actions). Disabled by default: turn it on in the entity's settings if an automation needs it |
| Something to resume | On while the speaker has something stopped part way that it can carry on with, with what it is and how far through in attributes |

---

## Actions

| Action | What it does |
|---|---|
| `crow_media_player.start_sleep_timer` | Pause a speaker after some minutes, or at the end of the song, turning the volume down first |
| `crow_media_player.cancel_sleep_timer` | Turn a sleep timer off and put the volume back |
| `crow_media_player.set_alarm` | Set a wake-up alarm (returns its `alarm_id`) |
| `crow_media_player.delete_alarm` | Remove an alarm |
| `crow_media_player.play_station` | Play a radio station by name, starred in the card or from Radio Browser |
| `crow_media_player.play_pinned` | Play something pinned in the card by its name |
| `crow_media_player.play_mood` | The AI chooses songs for a mood and Music Assistant plays them |
| `crow_media_player.play_mix` | Play a Made for You mix by its name, shuffled or in order, now, next or at the end of the queue |
| `crow_media_player.make_mixes` | Make the mixes again now |
| `crow_media_player.resume` | Carry on with what a speaker was playing when it stopped, from where it stopped |
| `crow_media_player.pause_everywhere` | Pause every speaker and TV that's playing, with an optional list to leave playing |
| `crow_media_player.forget_history` | Delete every play recorded by Home Assistant |
| `crow_media_player.check_new` | Check for new episodes and releases now |

Events for automations: `crow_media_player_track_played` (every play recorded), `crow_media_player_sleep_timer_ended` and `crow_media_player_alarm`.

Example: "Bedtime" turns the bedroom lights down and starts a 30 minute sleep timer.

```yaml
actions:
  - action: light.turn_on
    target: { entity_id: light.bedroom }
    data: { brightness_pct: 20 }
  - action: crow_media_player.start_sleep_timer
    data:
      entity_id: media_player.bedroom
      minutes: 30
```

---

## The Card

Everything here is the card's, in the App and the Standard layouts alike. See [The app](#the-app) for the App's own screens.

> With AI off, the music info panel shows **Discogs** details, films and TV use **TMDB** (with a free key), **TVmaze** and **Wikipedia**, and everything else works as normal (see [When AI is off or can't help](#when-ai-is-off-or-cant-help)).

### The player

- **Built for iPhone**: touch targets, long-press handling and layout are all iPhone-first, and it works just as well on a tablet, a computer or a wall screen
- **Modern design**: choose a **Classic** solid card or a **Glass** frosted-glass card, with an Auto / Light / Dark theme setting, rounded corners and customisable accent colours. With Glass, the card's confirmations, choosers, messages and PDF preview use Liquid Glass too
- **Skins**: twelve whole-card looks, each with a light and a dark version (see [Skins](#skins))
- **Compact and full size**: toggle between full album art and a space-saving mini player
- **Full media controls**: play/pause, skip, shuffle, repeat, and seek with the progress bar
- **Double-tap to seek**: double-tap left or right of the artwork to go back or forward 15 seconds
- **Favourites** and **Save as Playlist**: see [Favourites](#favourites) and [Save as Playlist](#save-as-playlist) below
- **Double-tap to pin**: double-tap the *centre* of the artwork to pin whatever's playing (a song, film, TV show or radio station), with a burst of red hearts floating up from the tap (grey for unpinning; the hearts can be turned off with **Artwork Hearts** in Appearance, the pin itself always works)
- **Pinned badge**: a small pin appears in the bottom-left corner of the artwork whenever what's playing is pinned, and updates live whichever pin button was used. Tap it to unpin
- **Artwork tap actions**: a single tap opens the info panel (music: AI Info or Discogs; TV and films: Media Info; live radio with song details: that song's info); double-tap the edges to seek and the centre to pin; long-press opens the lyrics for music, or the Apple TV remote while a show, film or video app is playing (or when nothing is showing on an Apple TV)
- **App-aware info**: with AI on, tapping the artwork while something that isn't a film or series is playing opens info made for the app: YouTube, Vimeo, TikTok and Dailymotion videos (the video, the channel, topics and a fun fact), Twitch streams (the streamer, the game, similar streamers), sport (the event and the teams, with no live scores), news channels, workouts in Apple Fitness+, Peloton and the like, podcasts, and apps and games open on the Apple TV, including Netflix and others when they aren't saying what's on. The app's icon sits where a poster would, and YouTube, Twitch, Vimeo and TikTok have a **Find on** button for the app's own search. Personal videos (Photos, or a file name like IMG_2041.mov) get a simple panel instead of a wrong film match, and music apps on the Apple TV open the song's own info
- **Artwork zoom**: tap the mini album art in an info panel or album view to see a larger version
- **Discover button**: on the left of the controls bar on every speaker; turn off **Always Show Discover Button** in Player & Controls to hide it. On an Apple TV the Remote button uses that spot instead (the library is always in the quick menu)
- **Apple TV Remote button**: on Apple TVs, a Remote button on the left of the controls bar opens the remote in one tap; toggle **Apple TV Remote Button** in Player & Controls
- **Button icons**: choose the icon for the Discover and Remote buttons from ready-made icons, or use any Home Assistant icon (for example `mdi:bookshelf`), in Appearance or with `discover_icon` / `remote_icon` in YAML
- **Volume control**: a slider or +/− buttons, with an optional separate volume entity for each speaker (an amplifier or receiver, for example), set on that speaker's own page in the editor
- **Volume HUD**: a sleek overlay showing the level, fading after 1.5 seconds
- **Mute**: tap the volume badge or speaker icon to mute and unmute
- **Display names and startup volume**: give any speaker a short name on its page in the editor, used everywhere the card shows a speaker (the speaker menu, the summary pill, group sheets, Announce, messages), and a volume to start at
- **Automatic artwork**: when a speaker sends none, the card finds the cover itself
- **Artwork crossfade**: an optional fade-to-black between songs
- **Player icon themes**: eight icon sets: Standard, Modern, Robot, Chunky, Retro, Sharp, Pixel and LCD
- **Controls theme**: 12 colour presets for the control icons: Classic, Vivid, Warm, Ocean, Rose, Forest, Neon, Soft, Midnight, Gold, Retro and Ember
- **Ambient glow**: takes the main colour from the artwork for a subtle glow, and optionally behind list rows (**Row Glow**)
- **Row swipes**: swipe a row right or left for its most useful actions, as in Apple's Mail app: right for "do it" actions such as Add to Queue, Play Next or Pin, left for "manage" ones such as Info, Remove or More. A short swipe shows the buttons, a long swipe does the one nearest the edge straight away, and press and hold still opens the full menu. Works on songs, library items, history, pins, films and shows throughout the card; turn it off with **Row Swipes** in Appearance
- **Keyboard shortcuts**: on a tablet or computer with a keyboard (see [Keyboard shortcuts](#keyboard-shortcuts))
- **Follows what's playing**: the card switches to whichever player starts playing, but holds on the player on screen while you're using it: while the remote, an info panel, the library, the lyrics or a menu is open, and after you pause or stop it
- **Radio Mode indicator**: tap the radio icon to turn Radio Mode off straight away
- **LIVE station identification**: a LIVE pill appears on the artwork while a radio stream plays, on any speaker. Tap it for the station's format, country, votes, website and description, and the artwork changes to the station's own logo when there is one. Stations played from the Music Assistant library are identified from Music Assistant itself. When a station sends real song details, tapping the *artwork* opens that song's info with the station shown as a badge
- **Live / Podcast / Audiobook pill**: an optional badge on the artwork saying what's playing (off by default)
- **Several kinds of player**: Apple TV, HomePod, Music Assistant speakers and other media players, all from one card
- **Audio quality**: while a song plays on a Music Assistant speaker, the info panel shows its quality, such as **Lossless**, **Hi-Res Lossless** or the lossy format (AAC 256 kbps), with the bit depth, sample rate and source (needs Queue Actions)
- **Sleep timer**: **Sleep Timer** in the quick menu pauses after 15, 30, 45 or 60 minutes, or at the end of the song, episode or chapter, turning the volume down gently over the last half a minute and putting it back afterwards. The time left shows in a pill at the top of the artwork (a small moon on the mini artwork in compact mode); tap it to change or turn off the timer. With the integration it runs in Home Assistant, so it keeps going with the dashboard closed and the phone locked
- **Friendly messages**: messages appear inside the card. Home Assistant's own "Failed to perform the action" bar never pops up over the dashboard: when something fails (an Apple TV button, a volume change, an announcement, grouping speakers), a short message in the card says so instead, and error messages stay up long enough to read
- **Tactile feedback**: glow and blur effects when buttons are pressed

### Favourites

Your Music Assistant favourites, from anywhere in the card.

- **The heart**: in the expanded player (in every skin), a heart at the right of the song's name shows whether it's one of your favourites (filled when it is). Tap it to add the song or take it off
- **Hold or swipe** any song (in the library, Your Mixes, Music History, Up Next and so on) for **Add to Favourites** or **Remove from Favourites**. Albums, artists, playlists and radio stations have the same in their menus, as do queue rows (hold, or swipe right), AI album and artist results, an album's versions list, and the hold menus of radio stations and podcasts when Music Assistant has one of that name
- **Info panels**: a song's or album's info panel has a round **Favourite** button in the row under its artwork, next to **Pin**
- **The quick menu** and the queue's ⋮ menu have **Add to Favourites** (or **Remove from Favourites**) for the song playing now, right after Pin Song
- **It says so straight away** ("Adding … to Favourites…", then "… added to Favourites"). For the song playing now, the heart fills at once and a burst of pink hearts floats up from the artwork (grey when it's taken off; the hearts follow the **Artwork Hearts** setting)
- **In Discover**: **Favourites** has a row each for Songs, Albums, Artists, Playlists and Stations (those with at least one), with how many there are. A row opens the list, where everything plays, opens, holds and swipes as it does in the library. Music Assistant's own built-in Favourite Songs playlist is left out of Playlists (its songs are under Songs). It updates straight away when you add or take something off
- **Finding the song**: a song from an album's tracklist (a soundtrack, say, whose songs are by other artists) is found in Music Assistant by its name and album when its artist doesn't match
- **How it works**: through the Crow Media Player integration (any song, even one playing on an Apple TV or HomePod, found in Music Assistant by its name), otherwise through Queue Actions, otherwise Music Assistant's own Favorite button for the song playing now (which can only add)
- **Turning it off**: **Favourite Button** in Player & Controls hides the heart (`favourite_button: false`). **Favourites** just above it turns off adding favourites from the card altogether (`favourites: false`): the heart, Add to Favourites in the menus and swipes, the info panels' Favourite button and Double-Tap Artwork's Favourite all go (double-tapping pins instead), while your favourites stay listed in Discover
- **Double-tap to favourite**: set **Double-Tap Artwork** to Favourite in Animations (`double_tap_artwork: favourite`) to have double-tapping the centre of the artwork add the song playing now to Favourites instead of pinning it. Double-tapping again takes it off, and films, TV shows and radio stations are still pinned

### Save as Playlist

Save songs as a new playlist in Music Assistant's own library. It then shows in Discover → Playlists and the Music Assistant app.

| What | Where |
|---|---|
| The whole queue, in order | Queue ⋯ → **Save Queue as Playlist** (under Pin Song) |
| A Made for You mix | The mix's **Save** button, or hold the mix (keeps this week's version after the mix is made again) |
| A chart | Its ⋯ menu and hold menu (the songs Play All would play), and a pinned chart's hold menu |
| Music History | ⋯ menu (the plays showing, each song once) |
| AI Recommendations and AI Search | The **Save** button on the results |
| An artist | The **Save** button on their page (their songs) |
| A pinned queue | Its hold menu and its page (the pinned queue is then linked to the playlist) |
| Pinned songs | Pins ⋯ → **Save Pinned Songs as Playlist** |
| A recap | Music Recap ⋯ and a pinned recap's hold menu (its top songs) |
| Favourite songs | Favourites ⋯ → **Save Favourite Songs as Playlist** |
| A song and its similar songs | The song's info panel ⋯ → **Save Similar Songs as Playlist** |

- **The Save button**: pages of songs with a row of buttons under the title (a chart, Music History, Music Recap, a pinned recap, Pinned Songs, AI Search song results, a mix, Favourite Songs, and Recently Added, where the buttons work on the newest 50 songs) also have **Save** there, shown only when there are songs to save
- **Naming it**: you name it first (AI can suggest one). Saving always makes a new playlist
- **Finding the songs**: songs known only by name are found in Music Assistant, and any it can't find are left out and counted
- **How it works**: through the Crow Media Player integration, otherwise through Queue Actions (songs with a Music Assistant address only)

### Keyboard shortcuts

On a tablet or computer with a keyboard, tap the player once and these keys control it. Press **?** in the card to see the list at any time.

| Key | Does |
|---|---|
| **Space** or **K** | Play or pause |
| **→** / **←** | Next / previous song |
| **Shift + →** / **Shift + ←** | Forward / back 10 seconds (when the player can seek) |
| **↑** / **↓**, or **+** / **−** | Volume up / down |
| **M** | Mute |
| **S** | Shuffle |
| **R** | Repeat |
| **L** | Lyrics |
| **I** | Info |
| **Q** | Queue |
| **B** | Library |
| **/** | Search the library |
| **Esc** | Close a menu or panel (in a search box, the first Esc leaves the box) |
| **?** | Show these shortcuts |

- **Only the player you last tapped responds**, so two players on one dashboard don't both react to a key
- **Typing is never caught**: keys typed into a search box (or anywhere else on the page) go to that box
- **While a panel is open**, ↑ and ↓ scroll it instead of changing the volume; use **+** and **−** for the volume
- **Home Assistant's own shortcuts** (such as **E** to search entities) still work; only the keys above go to the card, and only while you're using it
- Turn them off with **Keyboard Shortcuts** in the editor's Appearance section, or `keyboard_shortcuts: false` in YAML

### Search

- **Search in the quick menu** opens AI Search when AI features are on: describe what you want to hear ("upbeat 80s pop", "songs like Bohemian Rhapsody", "something to study to") and press Enter for up to 18 matching songs, each with a short reason. **Play All**, **Shuffle**, **Queue All** and **Play Next** act on the whole list, and **Export Results to PDF** saves it. Tap a song for its info, long-press for the enqueue menu
- **The blue Search button** beside the box runs a normal Music Assistant search for the same words instead (artists, albums, songs and playlists together). Back from those results returns to AI Search with your words still in the box
- **With AI off**, Search opens the normal library search straight away. Back from its results returns to an empty search box, then to the player
- **In Discover**, the search box at the top does the same, and the Songs, Artists and Albums tabs each have an AI search button beside their own search bar, returning matching songs, artists or albums. Set **Library Search** in the editor's Discover section to **AI Enhanced Search** to have pressing Search in those tabs use AI too
- **Recent Searches**: a category at the top of Discover listing every search you've run (Music Assistant, the iTunes-backed Podcasts, Movies & TV and Radio searches, and AI searches alike), up to 50, most recent first; each with an icon for the kind of search (a sparkle for AI searches); tap one to run it again, hold or swipe it to search again or remove it, or use **Clear Recent Searches** in the ⋯ menu (with an iOS-style confirmation)

### Quick menu (⋮)

Related actions are grouped into sub-menus so the menu fits on a phone screen: tap a group (shown with › and how many items it holds) to slide its items in, and **‹** at the top to go back. A group with only one item available shows that item directly. The menu always fits between the status bar and the bottom of the screen, and scrolls if it needs to.

| Item | Notes |
|---|---|
| **Find & browse** | |
| Resume | Carry on with what a speaker was playing when it stopped (with the integration) |
| Queue | Music Assistant speakers |
| Search | AI Search, or the normal library search when AI is off (see [Search](#search)) |
| Discover | Opens Discover, the library |
| **Discover & build** | |
| Vibe | Opens the Vibe queue builder |
| AI Recommendations | Song, film or show suggestions, up to 18 results |
| AI Artist Radio | Builds an artist radio queue |
| Add to Queue › | Add Similar Songs, Add Songs from Same Genre, Same Year, or Same Genre & Year, and Add Album |
| Radio Mode | Music Assistant's Radio Mode ("Don't stop the music") |
| **What's playing** | |
| Lyrics | Opens or closes the lyrics |
| Visualiser › | Album Artwork, any visualiser style, or Shuffle Each Song, on this device until the page is refreshed or closed; the current choice is highlighted |
| Screensaver › | An **Auto Start** switch at the top (whether the screensaver starts by itself on this device; it flips in place without closing the menu), then any screensaver style to start now |
| Skin › | Crow (Original) or any of the twelve skins, on this device only; hidden when **Skin in Quick Menu** is off |
| Full Screen | Fills the whole screen (see [Full screen](#full-screen)) |
| Sleep Timer | Pause after a set time or at the end of the song; shows the time left while it runs |
| Alarm | Wake-up alarms (with the integration); shows the next alarm's time |
| Pin / Unpin | Pins whatever's playing (song, radio, podcast or audiobook) |
| AI Mood Match / AI Trivia | While a film or show is playing |
| Remote Control | Apple TV only: opens or closes the remote |
| Open App | Apple TV only: the remote's Apps grid |
| Find Soundtrack | While watching on an Apple TV |
| **Recaps, export & sharing** | |
| Recaps › | Music Recap, Video Recap, Play Time (with Home Assistant's Apple TV integration and this one) |
| Export › | For what's playing: Lyrics (when the song has them), then CD Case Printables for a song or DVD / Blu-ray Case Printables for a show or film. Then Listening Report, Your Month in Music, Recently Played, Watch Report, Play Time Report (with the Apple TV integration) and Pinned Items (see [Export to PDF](#export-to-pdf)) |
| Share & Announce › | Share (see [Sharing](#sharing)), Announce, Send Message |
| More Info | At the bottom: opens the info panel for what's playing |

> The AI entries (Vibe's AI features, AI Recommendations, AI Artist Radio, the Add to Queue songs, AI Mood Match, AI Trivia, Find Soundtrack) only appear when **Enable AI Features** is on. The same goes for the AI entries in the queue's ⋮ menu and in every long-press menu.

### Visualiser

Start it from **Visualiser** in the quick menu, or have it start by itself with **Start Automatically** in the editor's Visualiser & Screensaver section. In place of the album artwork while music plays, visuals that move in time with the song, in the album's own colours. Eleven styles, or **Shuffle Each Song**:

- **Spectrum Equaliser**: LED bars with falling peaks
- **Radial Equaliser**: bars in a ring around the spinning cover
- **VU Meters**: a pair of backlit analogue meters
- **Waveform**: glowing oscilloscope lines
- **Vinyl Turntable**: the cover as the record label, with a tonearm that moves across the record through the song
- **Cassette Deck**: the tape winding from one reel to the other
- **Pulse Particles**: sparks bursting out on the beat
- **Synthwave Grid**: a neon horizon rolling in time with the tempo
- **Synced Lyrics**: the current lyric line, large, with the lines before and after faded
- **Liquid Colour**: slow blobs of the album's colours swelling with the music
- **Code Rain**: columns of glowing green characters, falling faster and brighter the busier the music

Speakers don't send their sound to the dashboard, so the visuals follow each song's tempo (looked up on Deezer), where the song is up to and its synced lyrics; with **Play on this device** they follow the actual sound. It shows while music is playing, and pausing or stopping goes back to the artwork. Radio streams get the visualiser too; films, TV, podcasts and audiobooks keep their artwork. Tap the visualiser to go back to the artwork. Both the Visualiser and Screensaver items can be hidden from the quick menu in the editor.

### Screensaver

Start it from **Screensaver** in the quick menu, or have it start by itself with **Start Automatically** in the editor's Visualiser & Screensaver section: over the full-size player's artwork, or over the whole screen with **Full Screen** switched on. Started by itself, it appears after a chosen time (30 seconds to 1 hour) with the card left alone, whether or not music is playing. Tap anywhere on it to close it. **Auto Start**, a switch at the top of the quick menu's **Screensaver ›**, turns starting by itself on or off for that device without opening the editor. Eleven styles, or **Shuffle** to change style every five minutes:

- **Album Wall**: a grid of recent album covers, flipping over one tile at a time
- **Rain on Glass**: raindrops gathering and running down a window over a blurred album cover, each drop showing the cover upside down like a little lens
- **Ambient Aurora**: an aurora slowly shifting through greens, teals, blues, violets, pinks and ambers, with curtains of light swaying across a starry sky
- **Lava Lamp**: glossy blobs rising, merging and sinking in a glowing lamp, in the colours of the last song's album cover
- **Night Sky**: thousands of twinkling stars and the Milky Way flowing slowly over hazy hills and pine trees, the odd shooting star, and tonight's moon in its real phase
- **Fireplace**: flames licking up in the dark, white-hot at the base and cooling to red at the tips, with sparks rising
- **Ocean**: a rippling sea under a sky that follows Home Assistant's sun (dawn pink, midday blue, dusk orange, and the moon and stars at night). Now and then dolphins leap, seabirds glide over or a whale spouts and lifts its tail. The weather entity sets the clouds and the sea: glassy when it's still, choppy with white caps in the wind, rain on the horizon, and silent lightning in a storm
- **Clock & Weather**: a big clock and the date over an animated sky with clouds, sun, moon, stars, rain, snow or lightning to match the weather
- **Flip Clock**: split-flap digits that flip over as the minutes change
- **Analogue Clock**: a dial with a smoothly sweeping second hand, in any of twelve faces chosen in the editor (Luxury by default)
- **Word Clock**: the time spelled out in a grid of letters, such as "IT IS TWENTY PAST TEN", lit in the album's colour
- **Info Screens**: one full-colour screen at a time, each a plain colour with one large, gently animated visual, changing by itself (every 15 seconds unless you choose otherwise). In full screen you can also swipe left or right, or use the arrow keys, to go back and forth; over the artwork they just change by themselves. A screen with nothing to show is passed over:
  - **Time**: the time and date, large
  - **Today**: dials for the volume, songs played today and time spent listening, with what's switched on (shuffle, repeat, mute, the sleep timer). The counts are for the speaker named on the screen, from midnight to midnight: a song skipped part-way counts only until the next one started, and a play seen twice counts once, so the listening time can't be more than the time since midnight
  - **Up Next**: the next songs in the Music Assistant queue with their album artwork (looked up when the queue has none), sliding in one after another
  - **Lyrics**: every line of the song gliding smoothly up as it plays, the line being sung large and bright, like the card's own synced lyrics
  - **Today's Calendar**: the rest of today from the calendars chosen under **Calendars** in the editor, the next event larger. With no calendars chosen, or nothing left today, it isn't shown
  - **Timers**: every Home Assistant timer that's running or paused, as a countdown inside a ring that empties (turning amber, then red, as it runs out), with the time it ends
  - **Shopping**: what's still to buy on your shopping lists (to-do lists named shopping or groceries)
  - **To-Do**: what's still to do on your other to-do lists, with due dates
  - **Rooms**: the temperature (coloured from blue when cold, through green, to red when hot) and humidity in each room, grouped by your Home Assistant groups or floors, from the temperature and humidity sensors in your areas, warmest first (sensors not in an area, often outdoor ones, are left out; a room's own temperature sensor is used rather than a radiator valve's, a thermostat's or a gadget's, which only count when the room has nothing else)
  - **Heating**: a dial for every thermostat (smaller when there are more), grouped by your Home Assistant groups or floors, with the temperature now, its ring coloured by the temperature (blue when cold to red when hot, pale when off), and what it's set to
  - **Fans**: every fan that's on, with its speed and whether it's oscillating; smart plugs count too when they're named for a fan, given a fan icon or shown as a fan with Home Assistant's Switch as X
  - **Lights On**: every light that's on, by room, with its brightness (light groups aren't counted twice). Only while a light is on
  - **Blinds & Covers**: blinds, curtains, shades and awnings that are open, and how far
  - **Occupancy**: each room with an occupancy, presence or motion sensor, lit while someone's in it (for five minutes after the last movement, with motion sensors) and how long for
  - **Doors & Windows**: what's open and for how long, as a list with a door, window or garage door icon for each. It finds every door, window, garage door and opening sensor in Home Assistant by itself, by room, with nothing to set up, and only shows while something is open
  - **Security**: the alarm's state and every lock, unlocked ones highlighted
  - **Doorbell**: the picture from every doorbell camera, refreshed every twenty seconds (every minute over the artwork), fetched at the size they're shown, with when it rang for half an hour after it rings (from a doorbell event, or a doorbell or ding sensor, on the same device or in the same room). A camera counts as a doorbell when its name, entity ID or device says doorbell, when its icon is a doorbell (such as `mdi:doorbell-video`, set under the entity's settings in Home Assistant), or when its device has a doorbell event. A doorbell without a camera shows only for half an hour after it rings
  - **Cameras**: the latest picture from every camera, three to a row (two on a phone held upright), refreshed every twenty seconds (every minute over the artwork), fetched at the size they're shown. A camera that shows up several times (its HomeKit, snapshot and last recording entities) is shown once, its HomeKit picture first; live view entities are left out. Doorbell cameras are on the Doorbell screen instead, unless that's switched off
  - **Appliances**: washing machines, tumble dryers, dishwashers, air fryers, kettles, coffee machines, microwaves, ovens, slow cookers, bread makers and EV chargers while they're running, and for half an hour after they finish ("Finished 9 min ago", or "Boiled" for a kettle, paler). They're found by their icon (such as `mdi:tumble-dryer`, set under the entity's settings in Home Assistant), their entity IDs, their names or their device's name or model, so an air fryer called "Leonard" is still found from `switch.airfryer_plug` or its icon. Smart appliances show what they're doing and the time left. Ones on a smart plug count as running while the plug's power is over a few watts (with three minutes' grace for pauses, such as a dryer's cool-down), or while its energy (kWh) is going up quickly, and show how long they've been running (from Home Assistant's history) with the power or the energy used. A plug that measures neither counts while it's switched on, unless it's been on for more than six hours
  - **Robot Vacuum**: while it's out, its battery in a ring and what it's doing
  - **Printers**: ink, toner and drums under 20%
  - **Plants**: only plants that need attention: the Plant integration's problems, and soil moisture sensors under 20%

  Nothing is left out however many lights, rooms, thermostats, events, list items, doors or windows there are: a long list goes into two columns on a wide screen with its rows closer together, and if it still doesn't fit you can scroll it up and down (drag, or the mouse wheel); left alone, it scrolls slowly down and back up by itself, and the screen doesn't change until the whole list has been shown (and a moment more to read the last of it).

  Info Screens are light on the device: a long list's slow scroll is a single glide drawn by the graphics chip (nothing runs while it rests), Home Assistant is only looked through every couple of seconds however often it changes, camera pictures are fetched at the size they're shown, and everything waits while the dashboard is hidden (another app, another tab or the screen locked).

  **Dark Screens** (off by default, under **Info Screens** in the editor's Screensaver section) puts each screen on black, with its own colour (lightened to read on black) kept for the headings, rings, bars, icons and dots instead of filling the screen. On an OLED screen (most recent iPhones) black uses next to no power, so the battery lasts longer. In YAML: `screensaver_screens_dark: true`.

  Every screen is on unless you untick it. Choose which screens show, and how often they change, under **Info Screens** in the editor's Screensaver section. In YAML: `screensaver_screens` (a list of `time`, `today`, `upnext`, `lyrics`, `calendar`, `timers`, `shopping`, `todo`, `rooms`, `heating`, `fans`, `lights`, `covers`, `occupancy`, `open`, `security`, `doorbell`, `cameras`, `appliances`, `vacuum`, `printers`, `plants`), `screensaver_calendars` (a list of calendar entities) and `screensaver_screens_every` (seconds; `0` for swipe only in full screen). Bear in mind that Doors & Windows, Security, Occupancy, Doorbell and Cameras show what's open, which locks are unlocked, who's in which room and what your cameras see to anyone who can see the screen

A small clock and the date (and the weather) can sit in the corner of the styles that don't show the time themselves. No account or key needed.

**Full-screen screensaver.** While it covers the screen, the card underneath (and full screen, when it's open) rests: full screen stops completely and the card is only redrawn for real changes, and both catch up as soon as the screensaver closes. Turn on **Full Screen** under Screensaver in the editor to cover the whole screen, Home Assistant's header and sidebar included. Started while the card itself is in full screen (from its ⋮ menu → Screensaver, or by itself), it always covers the whole screen.

- **Every style is made for full screen**: the clocks and dials scale with the screen, the Album Wall keeps its covers square (more rows on an upright phone, more columns on a wide screen), and the others stay in proportion
- **Notches and home bars**: the clock and text stay clear of them on iPhones and iPads
- **Any tap on the dashboard counts as using it**, so it won't appear while someone is using a different card on the same screen
- **Works from a compact player too**, and only one card goes full screen at a time. It never starts by itself from the editor's preview, and closes when you switch to another view
- **Light on the processor**: on very large screens the animated styles cap how sharply they draw, so wall panels and Raspberry Pi kiosks stay cool
- **Keeping the screen on**: the card can't keep an iPhone or iPad awake inside the Home Assistant app. For a wall or bedside tablet, turn on **Keep screen on** in the app's **Kiosk mode**, or set Auto-Lock to Never

### Skins

Twelve whole-card looks, each with a light and a dark version, chosen under **Skin** in the editor's Appearance section:

- **Retro players**: Winamp Classic, Winamp Modern, iPod Classic, iTunes 2005, Windows Media Player and Walkman
- **Retro desktops**: Windows 98, Windows XP and Mac OS X Aqua
- **Modern**: Zune, Spotify Style and Terminal

A skin dresses every screen, panel, menu and pop-up of the card, with its own title bar, buttons, lists and fonts. Some add an LCD display with a seven-segment clock and a spectrum that moves while music plays; the iPod skin has a working click wheel (Menu, back, forward, play/pause, the centre button for More Info, and a finger round the wheel for the volume); and the Walkman skin turns the artwork into a cassette whose reels turn as the song plays. The Theme setting picks light or dark (or follows Home Assistant's own mode when Theme is Auto). **Crow (Original)** is the card's own look. With **Skin in Quick Menu** on (the default), each phone, tablet or computer can choose its own skin, remembered on that device. In YAML: `skin` (`winamp`, `winamp5`, `ipod`, `itunes`, `wmp`, `walkman`, `win98`, `xp`, `aqua`, `zune`, `spotify` or `terminal`) and `skin_menu`.

### Synced lyrics

Long-press the artwork while music plays to open the lyrics.

- **Songs on the radio** (full screen and the App): a station doesn't say how far into a song it is, so the lyrics beside the player are timed from when the card sees the song start, when the station moves on from another song. Tuned in partway through a song, the station's details show instead, and the lyrics start with the next song.
- **Smooth line-by-line scrolling**: the lyrics glide through each line like a teleprompter, arriving just as the next line starts, and the current line grows gently as it reaches its place. It follows the progress bar exactly, even straight after a seek
- Plain lyrics when timings aren't available
- Looked up in the background, so they open straight away. For a Music Assistant speaker, Music Assistant (asked on demand, so its lyrics providers such as Genius are used) and the LRCLIB lyrics site are asked side by side (see [Music Assistant's queue](#what-queue-actions-adds))
- **When the lyrics service can't be reached**, the lyrics say "Lyrics unavailable: Couldn't reach the lyrics service right now" (closing by itself like "No lyrics found") and the card keeps looking while the song plays, after 10 seconds, 30 seconds, a minute and two minutes; the lyrics show as soon as they're found, straight away if they're open. "No lyrics found" means the song really has none
- Double-tap to pause or resume the scrolling
- Swipe to look through the lyrics yourself; a few seconds after you let go, they glide back to where the song is
- Closes by itself when the song ends or changes (or stays open between songs with **Keep Lyrics Open Between Tracks**)
- **Translate Lyrics**: tap **⋯** in the top-left corner of the lyrics, then **Translate Lyrics**, for a translation under each line, with pronunciation for scripts such as Japanese, Korean or Russian. Uses the AI; each translation is kept, so it's instant next time. **Hide Translation** turns it off
- **Lyrics for any song**: the **Lyrics & Export** folder in a song's info panel menu (for any song, playing or not) holds **Lyrics** and the lyrics as a PDF. It appears once lyrics are found, with a spinner while they're looked up

### Info panels

**Single-tap** the artwork to open the info panel for what's playing, or tap any song, album, artist, film or show anywhere in the card.

**Music:**
- Year, label, length, fun fact and genre tags (tap a genre for its description). With AI on, tap the year for "This year in music"
- **Album pill**: tap to open the album and browse its tracks, with its own action bar; tap the album art to zoom
- **Band Members / Artist**: tap any member to open their bio with photo (tap to zoom), Known For songs and a fun fact
- **Similar Tracks**: up to 10; tap to open, long-press for the enqueue menu
- **New Releases**: above Similar Tracks, albums, EPs and singles the artist has put out in the last year or that are due soon, from MusicBrainz. Reissues and remasters don't count, and the section stays hidden when there's nothing new. Tap one for its songs, long-press to play or queue it
- **Audio Quality** on a Music Assistant speaker
- **Action bar**: Play Now, Add, Play Next, Add Album and Pin. **Play Now** closes the panel (and Discover) and takes you back to the player
- **Ask / Meaning / Story / Trivia** (AI): ask your own question about the song ("Who wrote this? Is there a live version?"), read what it means, how it came about, or try a quiz, with answers hidden until tapped. When one can't get an answer, the panel says why ("Limit reached", "Busy right now"…) with a **Try Again** button
- **Discogs panel**: the default when AI is off, and the fallback when the AI doesn't know a song: the same layout with the album's full tracklist and community rating. The header reads **Discogs Info** so it's clear where the details came from. Tap a track in the tracklist to open its own info; the track you're viewing is highlighted. Discogs rate limits are handled by backing off for 10 seconds when asked to slow down
- **Artist bios**: tapping an artist or band member always shows something: the AI bio when AI is on, otherwise the Wikipedia summary (marked "From Wikipedia")

**TV shows:**
- Poster (tap to zoom), genre tags, overview and cast
- **Similar Shows**: tap any to open that show's info
- **Seasons and episodes**: episode counts and air dates (from TVmaze when AI is off or doesn't know the show). New seasons appear as soon as TVmaze lists them
- **Episode pages**: the show's artwork, the season and episode, the title, air date and rating, tappable writer and director pills, the description and a fun fact. With AI on, **Ask**, **Trivia** and **Soundtrack** sit under the artwork
- Back from an episode returns to the show at the same scroll position
- **Season and episode lists** look like Discover's own list, with a thin line between rows. Hold a season (or swipe it left) for **Export Season**, a PDF of just that season's episodes. With AI on, hold an episode for **Info**, **Ask**, **Trivia**, **Spot It** and **Soundtrack**, swipe it right for **Soundtrack**, or left for **Trivia** and **More**; Ask, Trivia and Spot It open the episode with that answer already showing
- **Ask / Mood Match / Trivia / Spot It** (AI), **Where to Watch** and content warnings

**Films:**
- Poster (tap to zoom), title, year, genre tags, synopsis and cast
- **Similar Movies**: tap any to open that film's info
- **Ask / Mood Match / Trivia / Spot It** (AI), **Where to Watch** and content warnings

**People:** tap any cast member for their bio with photo (tap to zoom), Known For credits and a fun fact. With AI off, or when the AI doesn't know the person, the bio comes from Wikipedia. With AI on, person pages have **Ask** and **Trivia**.

**AI on the Wikipedia pages** (with AI on): a film's or show's **Wikipedia Info** page has **In Short** (what it is and why people watch it, without spoilers), **Key Facts** (year, who made it and who's in it, each name opening their page, seasons, episodes, runtime, network, genres and awards) and **Ask** (questions answered from the article). A biography from Wikipedia gets **Essentials**: the person's best-known songs, or films and shows, added by the AI.

**Info panel menu (⋯ in the header):**
- **Watch on YouTube**: opens a YouTube search for the song. For a film or show, **Watch Trailer** opens its trailer (also a round **Trailer** button beside Pin under the poster). Always uses YouTube, whatever your Share service. Turn it off with **Watch on YouTube** in the editor's Info Panels section
- **Play Trailer on** your Apple TV: for films and shows, the official trailer (found on TMDB, so it needs a key) opens in the YouTube app on the Apple TV
- **Copy to Clipboard**: the same as Share
- **Export Info to PDF**
- **Lyrics & Export** (songs): Lyrics, and the lyrics as a PDF
- **CD Case Printables (PDF)** for music, **DVD / Blu-ray Case Printables (PDF)** for films and TV shows, and **Export Episodes to PDF** for podcasts

**Find Soundtrack** (AI): from the quick menu while watching on an Apple TV, the long-press menu on Movies & TV items, and the **Soundtrack** button on Watch History titles and episode pages. It opens an AI Search for "Music from" the title.

### Movies & TV (TMDB)

Add a free **TMDB** key in the editor's **Info Panels** section (with the integration it's saved in Home Assistant and used for every card in the house, as it is from **Configure**), for posters, ratings, cast and episode details. Get one at themoviedb.org/settings/api (a v3 API key or a v4 Bearer token both work).

- **AI off**: TMDB is used for film and TV info
- **AI on**: **Try First** (Movies & TV, in Info Panels) chooses whether AI or TMDB is tried first; the other is the fallback
- **TMDB with AI Extras**: a third **Try First** choice: TMDB's details (poster, rating, overview, cast, seasons and similar titles) with the AI's Ask, Mood Match and Trivia buttons, content warnings and a fun fact. Songs have the same choice, **Discogs with AI Extras**: Discogs's details with the AI's fun fact, similar songs, and Ask, Meaning and Trivia
- **Movie & TV Matching**: **Best Guess** goes by the title. **Exact Match (TMDB)** works it out the way media servers do, from the title, the year and whether it's a film or a show, settled by TMDB's own ID, so remakes and same-name shows aren't mixed up
- **Not this one?**: if the panel picks the wrong title, tap it to choose another match
- **Where to Watch**: at the bottom of a film's or show's page, the services it's on in your country (the country set in Home Assistant), each with its logo and how it's offered (Subscription, Free, With ads, Rent · Buy), from JustWatch through TMDB. A tap opens the service's own search for the title, at the service's own address, so on a phone with its app installed the app opens (Prime Video, Netflix, Disney+, the Apple TV app, BBC iPlayer, ITVX, Channel 4, 5, NOW, Sky, Paramount+, HBO Max, BritBox, MUBI, YouTube and more); without the app it opens the service's website. Plans with ads count as the service itself and share its row (Amazon Prime Video and Amazon Prime Video with Ads are one row, as are Netflix and Netflix with Ads; Amazon Video's rent and buy join Prime Video's row too, as "Subscription · Rent · Buy"), an Amazon Channel (MUBI, Paramount+…) opens Prime Video, an Apple TV Channel opens the Apple TV app, and a service with no address of its own opens a web search. For a title TMDB has nothing on in your country, the AI is asked instead (when AI is on)

> **Recommended:** set **Try First** to **Discogs with AI Extras** for songs and **TMDB with AI Extras** for films and TV. You get the accuracy of Discogs's and TMDB's own records (the right year, label, cast, poster and rating) with the AI's extras on top. It usually uses less AI quota than AI First too.

### When AI is off or can't help

Every AI option (Search's AI results, Vibe, Recommendations, AI Artist Radio, the Add to Queue songs, Find Soundtrack, Ask, Trivia, Mood Match and the Announce / Send Message Improve buttons) is hidden throughout the card while **Enable AI Features** is off, including in the quick menu, the queue's ⋮ menu and every long-press menu, and the card never contacts the AI agent. Where a panel normally gets its details from the AI, it uses a free source instead, both when AI is off and when the AI doesn't recognise something:

| What | Fallback |
|---|---|
| Song info | Discogs |
| Album view (tracklist, year, label, genres) | Discogs |
| Film and TV info | TMDB (with a key), then TVmaze for TV shows, then Wikipedia |
| TV seasons and episodes (counts, titles, air dates, summaries) | TVmaze |
| TV Tonight (UK) | The Freeview programme guide, with channel logos |
| Artist, band member, cast and director bios | Wikipedia |
| Genre descriptions | Wikipedia |

None of these need an account or key apart from TMDB. TVmaze also fills in anything missing from an AI or TMDB TV panel, and a panel built entirely from TVmaze reads **TVmaze Info**.

**When the AI is struggling.** If the AI runs out of quota, keeps timing out, can't sign in or has no agent, the card pauses it and goes straight to the fallbacks above instead of waiting for each request to fail. You get a single message when a pause starts. While it lasts, features that need the AI (such as AI Search and Similar) say **AI Paused**, why, and when it'll be back, with a **Try AI Again** button, rather than asking you to set up an AI. The editor's **AI** section shows the same state and button. Panels with a fallback give the AI 25 seconds to answer before using it.

**Choosing which AI features run.** Under the master switch, **AI Features** lets you turn individual features off to save quota: **Look Up in Advance** (fetching AI info in the background before you tap; off by default), **Search and Recommendations**, **Ask, Meaning and Trivia**, and **Recap Summaries**. AI in the info panels is switched with **AI Details** in the Info Panels section. A "busy" answer from the AI service is retried once automatically, identical requests already on their way are shared rather than sent twice, and every prompt tells the AI to treat titles, descriptions and web text strictly as data.

### Discover (the library)

Categories: Recent Searches, Music History, Watch History, Play Time (with the Apple TV integration and this one), Recently Added, Pins, Favourites (Music Assistant's), Charts (when switched on), Made for You, Playlists, Artists, Albums, Songs, Radio, Podcasts, Audiobooks and Movies & TV. Discover opens from **Discover** in the quick menu on any speaker, Music Assistant or not: Movies & TV, Radio, Podcasts and Audiobooks don't need Music Assistant at all.

- Tap any item to play; open collections with a back button
- **Action bar**: Play All, Shuffle, Add, Play Next, Pin and Export. Shuffle plays the list once in a random order without turning on the speaker's own shuffle, so the next album still plays in order
- Long-press songs for the enqueue menu, or (with Row Swipes on) swipe right for Add to Queue and Play Next, left for Pin (or Remove) and More
- **Music History**: your last 10 songs; the ⋮ menu shows your last 50, 100, 250 or 500 instead, or clears history (with an iOS-style confirmation). A hero bar (Play All / Add All / Play Next / Export) acts on exactly what's showing. Tap a song for its info; long-press for Play Now/Next, Add to Queue, Pin, AI Artist Radio and Share, plus **Remove from History**, **Remove All Plays** (every play of that song) and **Never Log This Artist**, each confirmed first. Muted artists are listed under **Muted Artists** in the ⋮ menu, where you can unmute them. The ⋮ menu's **Export to PDF** offers a Listening report, Your month in music, or Recently played on a speaker
- **Watch History**: the films and TV equivalent, with **Show last** 50, 100, 250 and 500 in the ⋮ menu alongside Clear History. Long-press a title for Pin, Find Soundtrack, DVD / Blu-ray Case Printables and **Remove from History**, or open a title and long-press a viewing to remove just that one. A title's own page has an **Export** button for its watch history. Videos watched in the YouTube app get their own **YouTube** section, showing the channel and how many times you've watched each video, and never appear in Music History, Video Recap or the reports
- **Album, playlist and artist pages**: **Export** on an album page offers Tracklist, Lyrics booklet or CD case printables; playlists and artists export their tracklist
- **Charts** (off by default, switch it on in the editor's Discover section): under **Apple Music**, **Top Songs** and **Top Albums** for your country (the one set in Home Assistant). Below them, the charts on Deezer's front page: **Official Charts** (UK), **Charts** (Top Worldwide, your country, USA), **Trending**, **Popular Playlists**, **Most-streamed Artists** (their top songs) and **Most-streamed Albums**. Each chart opens on the Top 10, with Top 50 and Top 100 in the ⋯ menu, and the usual Play All, Add, Play Next, Pin and Export buttons. To play a chart without opening it, hold its row (in a section such as **Popular Playlists**, or **Top Songs** itself) and choose **Play All**, or swipe it left for **Play All**: a chart plays its Top 10, 50 or 100 (whichever you last chose), and an album plays whole. Songs are found through Music Assistant, and any it can't find are skipped and counted. Charts are fetched once a day and kept until midnight. A pinned chart sits in **Pins → Charts** and always opens the latest version. No account or key needed
- **Movie & TV charts**: a **Charts** row at the top of Movies & TV: **Apple TV** (Top Movies, Top TV Shows), **TVmaze** (TV Tonight, New on Streaming) and, with a TMDB key, **TMDB** (Trending This Week, Popular Movies, Now in Cinemas, Coming Soon, Top Rated Movies, Popular TV). Each chart has Pin and Export. In the UK, **TV Tonight** comes from the free Freeview guide, channel by channel with each channel's logo: what's on now with a progress bar, then the rest of the evening. Tap a programme for its picture, times, episode, synopsis, an **Info** button and a **Watch on** button for the broadcaster's live page or app. List your own channels (a regional BBC One or ITV1, say) under `tv_tonight_channels` in YAML
- **Podcasts**: search the Apple Podcasts directory, with **Podcast Charts** (Apple Podcasts' Top Podcasts for your country) at the top. A podcast's panel has **Play Latest**, **Add All** (the latest five, oldest first), **Sleep**, **Website** and **Pin**, with the podcast's own description from its feed, and **Export Episodes to PDF**
- **Audiobooks**: free, public-domain titles from LibriVox (via the Archive.org catalogue), with AI-assisted searching when AI is on. A book's panel has **Play** (or **Continue**, from the chapter you last played), **Add All** (every chapter, in order), **Sleep**, **LibriVox** and **Pin**, with the book's cover, its real chapter titles and its genre
- **Radio**: search radio-browser.info directly, or use **Browse Home Assistant Radio** to explore Home Assistant's own Radio Browser categories (Popular, By Country, By Genre and more; needs the [Radio Browser](https://www.home-assistant.io/integrations/radio_browser/) integration). Star your favourite stations
- **Movies & TV**: search films and TV shows, open their info and pin favourites
- **Made for You**: the integration's mixes (see [What the integration adds](#what-the-integration-adds)); by default their artwork shelf, **Your Mixes**, is at the top of the Discover page instead
- **Remembers where you left off**: reopening Discover returns to the section you were last in (a deliberate close resets it back to the top)

### Pins

Pin your favourites for one-tap access. All pins live together in **Pins** in Discover, grouped into Songs, Artists, Albums, Playlists, Queues, Radio, Podcasts, Audiobooks, Music Recap, Video Recap, Movies & TV and Charts.

- **What can be pinned**: radio stations, podcasts, audiobooks, films and TV shows, saved queues, recap snapshots, charts, and Music Assistant songs, artists, albums and playlists
- **How to pin**: long-press any item and choose Pin, or tap **Pin** in the row of round buttons in its info panel (it turns yellow and reads Unpin once pinned). For what's playing, double-tap the centre of the artwork. Unpin shows in red in every menu and happens straight away; only pinned queues and recaps ask first, since the snapshot can't be made again
- **Show Pins in Sections** (on by default): pinned items also appear at the top of their own section (Pinned Songs in Songs, for example); turn it off in the editor's Discover section so they only appear in Pins
- **Pin Queue**: save the current queue from the queue's ⋮ menu as a named snapshot (a copy, not a live link), also saved as a Music Assistant playlist (see [Music Assistant's queue](#what-queue-actions-adds))
- **Export Pins to PDF** from the Pins ⋮ menu
- **Clear All Pins** in the editor's Caches, Data & Support section
- With the integration, pins are kept for each person in Home Assistant and follow you between devices

### Vibe

Build a themed Music Assistant queue in one tap, from more than 100 vibes across 11 categories:

| Category | Examples |
|---|---|
| Energy | Energetic, Workout, Hype, Beast Mode |
| Calm | Chill, Meditate, Sleep, Bath / Spa |
| Focus | Study, Deep Work, Coding, Flow State |
| Mood | Happy, Melancholic, Nostalgic, Romantic |
| Social | Party, Pub Night, BBQ, Pre-Drinks |
| Activity | Sunday Morning, Cooking, Holiday |
| Decades | 50s through 2020s |
| Genre | Rock, Jazz, Classical, Hip Hop, Electronic, and 20+ more |
| Time | Morning, Evening, Late Night |
| Seasons | Summer, Autumn, Winter, Spring |
| Binaural & Noise | White, Pink, Brown and Green Noise; Delta, Theta, Alpha, Beta and Gamma Waves |

Decade vibes search your library for chart compilations first, then fall back to streaming. Genre and Social vibes search for curated playlists, falling back to Radio Mode. Every search term and artist is customisable in the editor's **Vibe Artist Seeds** section.

### The queue

- **Now Playing** row with animated sound bars; tap it for its info
- **Drag to reorder** (with Queue Actions), or long-press for **Reorder Queue**
- **Long-press any song**: Play Now, Play Next, Move to Top of Queue, Add to Queue, Pin Song, AI Artist Radio, Remove from Queue (with an iOS-style confirmation), Share and More Info
- **The queue's ⋮ menu**, grouped like the quick menu: Reorder, Jump to Current Track, Pin Song, **Add to Favourites**, **Save Queue as Playlist**, **Pin Queue**, **Transfer Queue** (move the queue to another Music Assistant speaker) · Search, Discover · Vibe, Recommendations, AI Artist Radio, Radio Mode, **Add to Queue ›** (Similar Songs, Same Genre, Same Year, Same Genre & Year, This Album) · **Share & Announce ›** (Announce, Send Message) · **Export Queue to PDF** · Clear Queue. Only what makes sense right now shows: the queue's own actions (Reorder, Jump to Current Track, Save Queue as Playlist, Pin Queue, Transfer Queue, Export and Clear Queue) need a queue the card can see, so they're left out for an Apple TV (which never shows its queue) and when nothing is playing; and AI Recommendations, AI Artist Radio and Add to Queue (built from the song playing now) are left out, here and in the quick menu, while a film, a TV show or nothing is playing
- **Working indicator**: while the card is adding songs (Add Similar Songs, Same Year / Genre, AI Artist Radio, Vibe), a small spinner shows inside the mini artwork and the speaker pill pulses. The first few songs are added straight away so the queue starts filling while the rest are found, and an open queue shows "Building your queue" until they're in. If only some are found, it says so ("Added 12 of 18 songs")
- **Ghost-Skip Healer**: when Music Assistant silently skips a song that failed to stream (an old Apple Music playlist entry, for example), the card looks it up again and queues the fresh match to play next. On by default, in Player & Controls

### Several rooms at once

- Play the same music on several Music Assistant speakers together
- **Choose Speakers**: tap the broadcast icon to pick speakers from a scrolling list, with Play kept at the bottom
- **Summary pill**: one compact pill shows the speaker you're controlling, with a count of the others playing along
- **Tap to manage**: a sheet lists every speaker in the group; tap one to control its volume, or × to remove it
- **Sync Volume**: matches every grouped speaker to the one you're controlling
- **Add a speaker**: a **+** button beside the speaker pill once something is playing
- Music Assistant's own fixed player groups (a stereo pair, for example) play as one speaker, but can't be folded into a separate group with others; that's a Music Assistant limit

### Play on this device

Turn the browser showing the card (your iPhone, a tablet or a computer) into a Music Assistant speaker, using Music Assistant's **Sendspin**. Needs **Music Assistant 2.10 or newer**.

- Turn on **Show "Play on this device"** in the editor's **Music Assistant** section
- Each device then opts in separately: tap **Play on this device** in the speaker menu on that device. It joins Music Assistant with a name like "James's iPhone (Safari)" (rename it in Music Assistant) and appears in the card like any other speaker
- **Browsers only**: it's offered in a web browser such as Safari, not in the Home Assistant app
- **Setting up**: the first time, the menu shows "Almost ready" for a few seconds, then "Ready — tap to play on this device". If Home Assistant still hasn't found it after 90 seconds, **Choose this device yourself…** lets you pick its entity
- **Connecting**: the speaker pill reads "This device · Connecting…" and pulses, and reconnects in the background (coming back to Safari, for example) stay quiet unless they take more than a few seconds
- **Disconnect this device** turns it off again. Only one browser tab plays at a time; if another tab took over, the menu offers to play here instead
- **If a song won't resume**: pressing play checks that sound actually starts, and if not, the card reconnects and restarts the song from the same spot
- **Locking the phone**: Safari pauses web pages when the iPhone locks, so music stops a few seconds later. Keep the screen on (or use a dedicated speaker) for longer listening
- **Volume** works as for any speaker, on top of the phone's own volume buttons. Each device remembers its own volume, starting at 50% the very first time
- **Music Assistant server URL**: leave blank to use your Home Assistant host on Sendspin's port **8927** (not Music Assistant's web port 8095). If you open Home Assistant over https, this must be an https address too, or the browser will block it

### Music Recap and Video Recap

Open from **Recaps ›** in the quick menu for a personal snapshot of your recent listening and watching.

- **Top Artists & Top Tracks**: top 10 each, by play count over the last 7 days; **Show Top 50** in the ⋮ menu expands both lists
- **⋮ menu**: Show Top 50 / Show Top 10, Play All, Add, Play Next, **Pin This Music Recap**, **Export Recap to PDF**, **Export Report to PDF** and Clear Listening History
- **Pinning a recap** saves a frozen snapshot under **Music Recap** in Pins; long-press a pinned recap to rename it
- **AI summary**: a short, warm write-up of your week, written fresh every time the panel opens so it always matches the numbers. Needs AI features; the stats themselves work without AI
- **Tap a song** for its info, **tap an artist** for their bio
- **What counts as a play**: a song has to play for 30 seconds (or half its length, whichever is shorter), so quick skips don't count. Radio, podcasts, audiobooks and announcements never count
- **With the integration**, Home Assistant records what plays on your speakers itself, so music played from the Music Assistant app, a voice assistant, an automation or a phone with every screen off still counts
- **Per person**: each Home Assistant user's history is kept separately
- **Video Recap**: the same for films and TV shows: Top Shows and Top Movies over the last 7 days, the AI summary, pinning, and both PDF exports. Tap a title for its info. Entries that are just a date (some sources report a recording's date instead of a title) are left out
- **Clear Listening History / Clear Watch History** in the ⋮ menu, with a confirmation. These are the same histories Music History and Watch History read from, so clearing either clears both

### Play Time

How long each Apple TV, HomePod and AirPlay speaker in the house plays, laid out like an iPhone's Screen Time. Open it from **Recaps ›** in the quick menu or **Play Time** in Discover. It needs the integration (which does the counting) and at least one device from Home Assistant's Apple TV integration. Everything that integration adds is counted, since Home Assistant doesn't reliably say which is a TV and which a speaker, and each is listed by its own name.

- **Week and Day**: switch at the top, and step back through earlier weeks and days with the arrows
- **The week**: the daily average, how it compares with the week before, and a bar for each day split into categories (TV & Films, YouTube, Music, Podcasts & Books, Other) with the average marked. Tap a day's bar to open that day
- **The day**: the day's total, how it compares with your daily average, and a bar for each hour
- **Categories**: the time in each, with the week's or day's total
- **Most Used**: the apps used longest (with their icons), then **Titles**: every show, film, video and song played, longest first, each with its artwork (a song's album cover, a station's logo, a show's or film's poster; tap the artwork to open its info panel). Home Assistant keeps a small copy of the picture each device showed as it played (in `.storage/crow_media_player_art`, the newest 600), so the artwork is there on every phone and tablet even if no dashboard was open. A title played before then uses the artwork the card already has, then looks it up (the iTunes Store, then Music Assistant). The same title in different apps or spellings is one row, with every app it was in
- **Devices**: the time on each device that played something, when there's more than one
- **Icons**: each device shows the icon Home Assistant shows for it (the one set on the entity, otherwise a speaker or a TV). Apps show their App Store icon, found by the id the Apple TV gives each app, so never the wrong app; one that can't be found shows its category's icon. Anything AirPlayed to a device (from Music Assistant, a phone or an app such as AirMusic) is counted as **AirPlay**, with its own icon, since Home Assistant reports the sender's name there, not an app
- **Facts**: the busiest day, or when something was first and last played, and how many times something was started
- **Details**: tap a category, an app, a title or a device for its own page: its daily average and total, its bar for each day of the week (or, for a category, each hour of the day), and what's in it, such as an app's titles and the devices it was used on, a title's days and devices, or a device's apps and titles. Everything on those pages opens its own details too, and **‹** goes back
- **Export PDF**: this week, this day or the last 30 days, with the same charts

Only time spent playing counts. An Apple TV on its Home screen, in a menu or showing a game that doesn't report itself as playing isn't counted. A short pause and carrying on is the same use; a new title or app starts a new one. The categories come from what each app tells Home Assistant, so an app that shares nothing about what's on is counted as Other.

### Sharing

Share is in the quick menu (**Share & Announce ›**), the info panels (⋯ → **Copy to Clipboard**) and the long-press menu on any queue row. It copies to the clipboard, with a message when it's done:

- **Music**: the song title and artist (plus the album, where shown) with a link to find the song on your chosen service
- **Films & TV**: the title, year and a short synopsis with a link to it on TheMovieDB
- **Choose your service** for music links in the editor's Discover section: YouTube Music (default), Apple Music, Spotify, Tidal, Amazon Music or Deezer

### Export to PDF

Almost everything in the card can be saved as a PDF. A preview opens straight away with a progress spinner, then shows the finished PDF with a **Download** button. Every type can be switched off in the editor's **Export & PDF** section; a type that's off disappears from every menu and action bar.

| PDF | Where to find it |
|---|---|
| Info | ⋯ menu on every info panel (music, Discogs, album, film and TV, season and episode, person, podcast, station and audiobook). The PDF button on a TV show's seasons page makes an episode guide |
| Lyrics | **Lyrics & Export** in music panels, quick menu **Export ›**, album pages (a lyrics booklet for the whole album) |
| CD Case Printables | ⋯ menu in music panels, quick menu **Export ›** while a song plays, album pages |
| DVD / Blu-ray Case Printables | ⋯ menu in film and TV panels, quick menu **Export ›** while a show or film plays, a Watch History title's ⋮ menu, and long-press on any Movies & TV row (Watch History, Video Recap, Movies & TV search, Pins) |
| Listening Report | Quick menu **Export ›**, Music History ⋮ → **Export to PDF**, the Music History hero bar's **Export**, Music Recap ⋮ → **Export Report to PDF** |
| Your Month in Music | Quick menu **Export ›**, Music History ⋮ → **Export to PDF** |
| Recently Played | Quick menu **Export ›**, Music History ⋮ → **Export to PDF** (choose a speaker) |
| Watch Report | Quick menu **Export ›**, Watch History ⋮ → **Export Report to PDF**, Video Recap ⋮ → **Export Report to PDF**, and a title's **Export** button for that title's history. Includes a YouTube section (videos, time, top channels and when you watch) whenever YouTube was watched in the period |
| Recaps | Music Recap and Video Recap ⋮ → **Export Recap to PDF**, and **Export** on a pinned recap |
| Play Time Report | **Export PDF** in Play Time (this week, this day or the last 30 days), quick menu **Export ›** (this week) |
| Pinned Items | Quick menu **Export ›**, Pins ⋮ → **Export Pins to PDF**, and **Export** on pinned songs |
| Lists & Results | Queue ⋮ → **Export Queue to PDF**, saved queues, album tracklists, playlists and artists, charts, AI Search and Recommendations (**Export Results to PDF**), podcast episodes (**Export Episodes to PDF**) |

- **Reports ask for a period**: Today, Last 7 days, Last 30 days, Last 90 days or All time
- **Album pages**: **Export** offers Tracklist, Lyrics booklet or CD case printables. Only the types that are on are offered, and if just one is left it goes straight to it
- **Music and other panels**: the title and artist as the heading, the artwork beside the Year / Label / Length / Genre rows, then everything else on screen in order: Fun Fact, Band Members, Similar Tracks in two columns, tracklists, and anything you've opened with Ask, Meaning or Trivia. Web addresses (a station's website or stream) are clickable
- **Films and TV**: the title and year as the heading, the poster beside the user-score ring and Type / Seasons / Creator or Director / Genre / Rated rows, then Overview, Fun Fact, Cast in columns, Similar and Where to Watch
- **Lyrics**: the song and band as the heading, the artwork beside the details, then the lyrics centred, running onto further pages as needed
- **Instant the second time**: finished PDFs are kept for the session, so reopening one doesn't fetch everything again
- **Friendly errors**: if a PDF can't be made, an iOS-style alert says why, such as "You're Offline", "No Artwork Found", "No Lyrics Found" or "Couldn't Make the PDF"
- **Glass**: with Style set to Glass, the preview, its alerts, the chooser and the Download button use Liquid Glass, in light and dark
- **Not this one?**: CD and DVD / Blu-ray cases have a **Not this one?** button under the preview (and on their error alerts). It lists other matches with their artwork, with a search box for anything else. Your choice is remembered on that device, and a film or show you choose is used by its info panel too

**CD case printables.** Print-and-cut inserts for a standard CD jewel case:

- **Sizes**: front cover 120 × 120 mm, back tray card 150 × 118 mm with fold marks for the spines, a 118 mm disc label with a 36 mm hole, and booklet pages
- **Artwork**: the album's own front and back covers from MusicBrainz and the Cover Art Archive first, then the info panel's artwork, iTunes album art (1200 px) and finally the now-playing artwork
- **No back cover?** The card makes a tracklist back from MusicBrainz in one to three columns, numbered by disc (D1-1) for multi-disc albums, with a faint copy of the front cover behind it (switch it off with **Cover on the Back**). A real back cover scan is never changed
- **Album artist**: taken from the album itself, not the song playing. Compilations credited to Various Artists leave out the artist line and spine name
- **No artwork anywhere?** A **No Cover Art Yet** alert offers **Make with Title Cards**, **Add Cover on MusicBrainz** and **Not Now**
- **Format marks**: a made tracklist back gets a small CD mark at the foot of each spine and a strip along the bottom with a Compact Disc mark, the label, year and running time. The marks are the card's own design, not any official logo, and can be switched off with **Format Marks**

**DVD / Blu-ray case printables.** Print-and-cut wraps for a standard DVD or Blu-ray case, for films and TV shows:

- **Sizes**: DVD wrap 273 × 183 mm, Blu-ray wrap 272 × 149 mm, each with a 14 mm spine, plus a 118 mm disc label. Pages are A4 or US Letter to match your region; set `cd_paper_size` to `a4` or `letter` to choose
- **Back and spine**: a colour gradient taken from the poster, headings in a matching accent colour, and a slightly darker spine showing the title. With **Cover on the Back** on, a faint copy of the poster fills the back panel
- **Films**: tagline, synopsis, a **Film details** grid (Written by, Music by, Cinematography, Produced by, Studio, Released, Country, Language, Box office, Budget), **Starring** with character names, and Directed by. A strip along the bottom shows the certificate (your local rating), running time, year, rating and genre
- **TV shows**: synopsis, an **Episode Guide** with every episode title (smaller text and two columns for long series), Starring and Created by, then a strip with the certificate, runtime, years, seasons, rating and genre
- **Where the details come from**: the info panel if you've opened it, then TMDB, TVmaze, Wikipedia, Wikidata and the iTunes Store. A TMDB key isn't needed, but fills in more
- **Titles with a colon** (Star Trek: Strange New Worlds, Mission: Impossible) are matched in full, and an exact match decides whether a title is a show or a film
- **Format marks**: a small DVD or Blu-ray mark at the foot of the spine, on the back and on the disc label; the card's own design, and can be switched off

The preview uses PDF.js, and the PDFs are made with jsPDF, loaded the first time you export. Artwork a site won't let the card copy is fetched through an image proxy; if that fails too, the PDF is made without it. The PDF fonts only cover Western characters, so other scripts are left out. In the Home Assistant app on iPhone the Download button may not save the file, depending on the app version; it works in Safari. When printing a case, choose **Actual size** (100%), not Fit to page.

### Announce and Send Message

**Announce** (quick menu → **Share & Announce ›**):

- Speaker search grouped by Home Assistant area
- A volume for all speakers, or each one
- Playing speakers pause and carry on automatically. On a Music Assistant speaker, Music Assistant plays the announcement itself and restores the music the moment it ends
- Announcement history with favourites
- **Improve** rewrites your announcement naturally (with AI on)

**Send Message**: push notifications to phones running the Home Assistant app, with several devices at once, live search, a custom heading, and **Improve** (with AI on).

### Apple TV remote

**Opening the remote**: tap the **Remote** button on the left of the controls bar, long-press the artwork while a show or film is playing on an Apple TV (or when nothing is showing), or choose **Remote Control** in the quick menu. In compact mode the card expands first. Music keeps its long-press for lyrics. Anything playing in a video app such as YouTube, Netflix or iPlayer counts as video, so long-press opens the remote rather than lyrics.

**Back to the artwork**: tap the **X** in the top-left corner, swipe down on the remote, long-press an empty part of it, or choose **Remote Control** again. A short hint about the touchpad and the holds shows the first three times the remote opens.

| Button | Action |
|---|---|
| **Touchpad** | Swipe to move (a longer swipe moves further, and resting your finger at the end keeps moving), tap to select, hold for the options menu in most apps. The whole pad is the touch surface, with a soft glow along the edge you swipe toward |
| **Back** | Back / menu. Hold for the Home screen |
| **TV** | Home screen, and wakes the Apple TV. Hold for Control Centre |
| **Apps** | A grid of the Apple TV's apps over the touchpad, like its own Home screen, with the open app highlighted: **Recently Used** (the four you open most) in bigger icons, then **All Apps** from A to Z. A search box filters them by name. In the app's full screen, Apps is a sheet over the whole screen, like Rooms, with an A–Z index down the side to jump to a letter (tap or slide along it); a tap on the bar closes it. Real icons come from the iTunes Store, with a coloured letter tile until then. Shows when the Apple TV shares its app list with Home Assistant. Also in the quick menu as **Open App**, and can be turned off with **Apps Button** |
| **Sleep / Wake** | Follows the Apple TV: Sleep (red, with a confirmation) when it's awake, Wake (green) when it's asleep. About eight seconds later, the card checks whether it worked |

**Keyboard panel**: while the remote is open, the moment the Apple TV's on-screen keyboard becomes active (searching in an app, entering a password), a text box appears over the card. Type on your phone's keyboard and the text goes to the TV as you type, a moment after each pause, so its search results follow along (**Live Typing**, on by default); **Send** or Return sends it straight away, and the × clears it on the TV too. With Live Typing off (`atv_keyboard_live: false`), the text is only sent when you tap **Send**. The panel finds the Apple TV's keyboard focus sensor from the entities Home Assistant already gives the dashboard, and looks again a minute later if it couldn't. No setup needed; toggle **Apple TV Keyboard Panel** and **Live Typing** in Player & Controls.

**Play Trailer on Apple TV**: in a film or show's info panel ⋯ menu (see [Info panels](#info-panels)).

**App icons**: with **Apple TV App Icons** kept in the editor's Caches, Data & Support section, the icons appear straight away after the app restarts and on your other devices.

### TV sound

When a HomePod (or another speaker) is an Apple TV's speakers, Home Assistant still says it's playing the last song it had, or passes on the film's title as if it were a song, as the Apple TV tells it little about what's on.

- **What the card shows instead**: what the TV is playing, on that speaker too (the app's icon and name, or the film or show with its poster), with **Sound from Living Room TV** under it and no AirPlay pill
- **The buttons**: play, pause and skip on that speaker go to the TV, and the volume stays with the speaker
- **Playing Elsewhere**: the speaker isn't listed while it's a TV's sound, as the TV is the same thing
- **TV Speakers** (Player & Controls) links each Apple TV to the speaker its sound plays on, so it switches as soon as the TV plays. Choose **The TV's own speakers** for a TV that never uses one. In YAML: `tv_sound: {media_player.living_room_tv: media_player.living_room_homepod}`
- **Spot TV Sound** (on to start with; `tv_sound_detect: false` to turn it off) works it out without a link:
  - when the speaker has the same title as an Apple TV that's playing (a film or show the TV passes on, so it isn't taken for a song)
  - or once the speaker's song has stopped more than 15 seconds past its end while an Apple TV is playing or paused
  - with several Apple TVs, the one in the same Home Assistant area
- **The remote's volume** (**+** and **−** on the full-screen remote, and its slider) works the speaker the Apple TV's sound plays on, as the Apple TV's own volume steps often do nothing then: the editor's Volume Entity for the TV if set, else its TV Speakers link, else the speaker showing as its sound. Each press is a 5% step

### Keep in Home Assistant

With the integration, everyone's pins, starred stations, saved queues, pinned recaps, lyrics, AI answers and the rest are kept for each person in Home Assistant, so they survive app restarts and follow you between devices. The **Keep in Home Assistant** switches in the editor's **Caches, Data & Support** section are on by default; switch one off to keep that kind of thing on the device only.

- **Pins**, **Lyrics**, **AI Info** (song info, bios, recommendations, listening and watch history), **iTunes Artwork**, **Wikipedia Artwork** and **Apple TV App Icons** each have their own switch. iTunes and Wikipedia Artwork only show without the integration: with it, Home Assistant already fetches and caches those lookups for the whole house
- Home Assistant's copy is loaded once per session and merged with the device's; Home Assistant's copy wins on conflict
- Your recent library searches, announcement history (favourites included) and the songs the AI has already added for each song are kept in Home Assistant too, so they follow you between devices. The first time a device connects, its lists are added to Home Assistant's; after that Home Assistant's copy is used, so something removed on one device stays removed on the others (`personal_persistent_storage: false` keeps them on each device instead)
- **Clear Persistent Storage** removes everything kept this way
- **Clear All Caches** clears every cache but leaves your own things alone: pins, saved stations and queues, Music and Watch History, muted artists, favourite announcements and remembered choices
- Clear All Pins, Clear All Caches and Clear Persistent Storage turn red and say **Tap Again to Clear** first, so nothing is cleared by a stray tap

---

## Visual Editor

The editor has a search box at the top that searches its own text: type any words from a setting's name, description or choices and only the matching settings show, with collapsed sections opened for you. There's also a **Reset All Settings to Defaults** button. Each section is a collapsible card.

| Section | Settings |
|---|---|
| Manage & Reorder Media Players | Drag to reorder; enable or disable; tap a speaker's name for its own page (Display Name, Startup Volume, Volume Entity, Music Assistant Speaker) |
| Player & Controls | **Startup & Navigation:** Auto Switch to Playing Device, Remember Last Selected Speaker, Show Media Player Selector, Startup View, Retain Current View. **Buttons:** Always Show Discover Button. **Apple TV:** Apple TV Remote Button, Remote Button Row Position, Favourites, Favourite Button, Apple TV Keyboard Panel, Live Typing, Apps Button, Spot TV Sound, TV Speakers. **Display:** Scroll Long Track / Artist Text, iTunes Artwork Fallback, Show Vibe, Show Live/Podcast/Audiobook Pill. **Volume:** Show Volume HUD, Show Volume Percentage. **Now Playing:** Sleep Timer, Ghost-Skip Healer |
| Music Assistant | **Play on This Device:** Show "Play on this device", Music Assistant server URL. **Radio:** Default Radio Mode on Startup (off by default) |
| Vibe Artist Seeds | The playlist search terms and radio fallback artists for each vibe |
| Discover | **Made for You Mixes** with **Show Your Mixes** (Top of Discover, In Made for You or Both). **Search & Pins:** Library Search (Normal or AI Enhanced), Show Pins in Sections, Share Track Service. **Charts:** Charts (off by default) with its Apple Music and Deezer switches, Movie & TV Charts with its TV Guide switch, Podcast Charts |
| Info Panels | A summary of where each panel's info will come from. **Songs:** Try First (AI First, Discogs First, or Discogs with AI Extras), New Releases, Audio Quality. **Movies & TV:** TMDB API Key, Try First (AI First, TMDB First, or TMDB with AI Extras), Movie & TV Matching (Best Guess or Exact Match). **Extras:** AI Details, Watch on YouTube |
| Lyrics | Synced Lyric Line Style, Keep Lyrics Open Between Tracks, Translate Lyrics, Cache Lyrics, Save Lyrics For (without the integration: with it, Home Assistant keeps lyrics on its own disk) |
| AI | **Enable AI Features** (off by default), AI Agent, AI Features (Look Up in Advance, Search and Recommendations, Ask, Meaning and Trivia, Recap Summaries), Announce TTS Service, and **Try AI Again** when the AI is paused |
| Visualiser & Screensaver | Start Automatically, then Start (Visualiser or Screensaver), After (Immediately for the visualiser, or 30 seconds to 1 hour), Visualiser Style or Screensaver Style. **Quick Menu:** Visualiser in Quick Menu, Screensaver in Quick Menu. **Screensaver:** Full Screen (off by default), Analogue Clock Face (Luxury by default), Info Screens (the screens to show, Calendars, Change Screen Every, Dark Screens), Show Clock, Weather |
| Export & PDF | **Enable PDF Exports**, then **PDF Types**: Lyrics, CD Case Printables, DVD / Blu-ray Case Printables, Format Marks, Cover on the Back, Info Panel PDFs, Listening & Watch Reports, Play Time Reports, Your Month in Music, Recently Played, Recaps, Pinned Items, and Lists & Results. All on by default |
| Caches, Data & Support | **Health & Support:** Run Health Check, Test AI and Report a Problem. **Keep in Home Assistant** switches. Then the AI, artwork, library and radio, announcement, icon, tempo and TV episode caches, Clear All Pins, Clear All Caches and Clear Persistent Storage |
| Backups, Health & Assist | With the integration, a link to its **Configure**, where these are kept for the whole house |
| Appearance | **Theme & Colours:** Skin, Skin in Quick Menu, Style (Classic or Glass), Theme (Auto, Light or Dark), Follow Home Assistant Theme, Controls Theme (12 presets), Player Icon Theme (8 sets), Button Icons, Accent Preset, and accent, volume accent, title, artist, button, +Add pill, volume %, background and lyrics colours, with a live preview. **Glass & Glow:** Remote Liquid Glass, Volume HUD Liquid Glass, Ambient Glow, Row Glow, Row Swipes, Keyboard Shortcuts. **Animations:** Artwork Crossfade, Artwork Hearts, Double-Tap Artwork, Resize Button Spin. **Full Screen:** Full Screen Button, Open in Full Screen, OLED Background, Animated Background, Animate For |

---

## Quick Start

```yaml
type: custom:crow-media-player-card
entities:
  - media_player.living_room_apple_tv
  - media_player.living_room_homepod
ma_entities:
  - media_player.mass_living_room
ai_features_enabled: true
ai_conversation_agent: conversation.your_ai_agent
tmdb_api_key: YOUR_TMDB_KEY
accent_color: '#007AFF'
controls_theme: classic
icon_theme: robot
use_ha_theme: false
lyrics_scroll_mode: highlight
ma_radio_mode: false
artwork_crossfade: false
ambient_glow: false
row_glow: false
row_swipes: true
keyboard_shortcuts: true
skin_menu: true
show_media_type_pill: false
pdf_enabled: true
cd_paper_size: a4
card_liquid_glass: true
show_pins_in_sections: true
```

`ma_entities` lists your Music Assistant speakers (for example `media_player.mass_kitchen_homepod`); they don't need to be in `entities` too. `ai_conversation_agent` is your AI's conversation agent (see [AI features setup](#ai-features-setup-optional)). AI features are off by default: leave out `ai_features_enabled` (or set it to `false`) for a card with no AI. `tmdb_api_key` is optional, and with the integration it can go in **Configure** instead. Every PDF type is on by default; `pdf_enabled: false` turns them all off, and `cd_paper_size` can be `a4` or `letter` (leave it out to match your region).

---

## Health Check and Reporting a Problem

In the editor's **Caches, Data & Support** section:

- **Run Health Check** sends one small, known request to each service the card uses (Home Assistant and Music Assistant, MusicBrainz, the Cover Art Archive, Discogs, the iTunes Store, LRCLIB, Deezer, Apple's charts, Wikipedia, Wikidata, Radio Browser, the Internet Archive, the Apple TV's app list, TMDB, TVmaze, the UK TV guide and the PDF library) and checks that it answers in time and that its answer still has what the card reads. Each gets a coloured dot and a plain line such as Working, Slow, Not reachable from this device, Key not accepted, or Its answer has changed. Features that are switched off show as off rather than failing
- **Test AI** asks your AI agent one tiny question to confirm it answers, and how quickly. It uses a little quota, so it's separate from the Health Check
- **Report a Problem** explains what helps most, runs the Health Check in the background, and offers **Open GitHub Issue** (with the versions, your device, which features are on and the Health Check results filled in) or **Copy Report**. API keys, entity names, addresses and anything personal are never included

If Apple's chart feeds can't be reached, the card falls back to Deezer's charts on its own. MusicBrainz sometimes answers "busy" when asked too often; the Health Check retries once and shows this as amber rather than red.

The card is split into a main file and parts that load when they're first used (the editor, PDF exports, the screensaver and so on), so dashboards open faster.

---

## Troubleshooting

**The card doesn't appear after installing**
- Restart Home Assistant after downloading, add the integration, then hard-refresh your browser (Cmd+Shift+R on Mac) or close and reopen the Home Assistant app on your iPhone.

**AI features are missing from the quick menu, or don't work**
- Check **Enable AI Features** is on in the editor's **AI** section; AI is off by default, and its entries are hidden until it's on.
- Check your AI service's integration is set up and working in **Settings → Devices & Services**, and that its API key is still valid. **Test AI** (Caches, Data & Support) shows whether it answers.
- With the integration, check an **AI Task** is chosen under **Settings → System → General → AI suggestions**.
- Check your agent is chosen as the **AI Agent**. Home Assistant's built-in Assist can't answer AI questions, so AI Search says "Search failed" with it.

**AI features say "The AI has reached its usage limit for now"**
- Your AI service's quota is used up; it usually resets the next day. Check your quota on the service's own dashboard.
- If you chose a model yourself, the service may have retired it: switch to a current one in the AI integration's settings.
- Setting **Try First** to **Discogs with AI Extras** and **TMDB with AI Extras** uses less quota.

**AI info has stopped appearing and the panels show Discogs, TVmaze or Wikipedia instead**
- The card pauses the AI after it hits its usage limit or stops answering, and uses the fallbacks meanwhile. Tap **Try AI Again** on the AI Paused message (or in the editor's **AI** section), or wait for the pause to end.

**Vibe queue plays only one song or none**
- Make sure the speaker has **Music Assistant Speaker** turned on in the editor, and use its `media_player.mass_*` entity, not the native HomePod or Apple TV entity.

**Custom colours don't work**
- Turn off **Follow Home Assistant Theme** in Appearance.

**Lyrics don't open**
- Long-press the artwork while a song is playing.

**Lyrics say "Couldn't reach the lyrics service"**
- The LRCLIB lyrics site isn't answering. Run the **Health Check** (editor, Caches, Data & Support): LRCLIB shows red while it's down. Songs that have had lyrics before still get them, and the card keeps looking while the song plays.
- On a Music Assistant speaker, add **Genius Lyrics** under Metadata providers in Music Assistant as a second source. Switching off Music Assistant's own LRCLIB provider makes Genius answer in seconds rather than minutes while LRCLIB is down (the card still asks LRCLIB itself).

**Send Message shows no devices**
- Install the Home Assistant app on your phone and sign in.

**Radio Mode turns itself on when the card loads**
- Check **Default Radio Mode on Startup** in the Music Assistant section is off.

**The PDF Download button does nothing in the app**
- Some versions of the Home Assistant app on iPhone won't save files. Open your dashboard in Safari and export from there.

**An Export option is missing**
- Check the editor's **Export & PDF** section: that type, or **Enable PDF Exports**, may be off. If every option in a menu is off, you'll see "Exports are switched off in the card settings".

**The CD case has title cards instead of artwork**
- Neither MusicBrainz nor iTunes had art for that album. The **No Cover Art Yet** alert links to MusicBrainz so you (or anyone) can add it.

**The case is for the wrong film, show or album**
- Tap **Not this one?** under the preview and choose the right one, or search for it. The choice is remembered.

**My printed case is the wrong size**
- Print at **Actual size** (100%), not Fit to page. For A4 or US Letter, set `cd_paper_size` to `a4` or `letter`.

**Where's the remote button?**
- It's on the left of the controls bar on Apple TVs. If it's missing, turn on **Apple TV Remote Button** in Player & Controls. You can also long-press the artwork while a show or film plays, or use **Remote Control** in the quick menu.

**Apple TV won't wake**
- Use **Wake** on the remote, or the **TV** button. Home Assistant can't always tell whether the Apple TV is on, so the Sleep / Wake button shows the last state it knows. If the card says it can't reach the Apple TV, check it's plugged in and on the network.

**Film or TV info is empty with AI off**
- Add a free TMDB key in the editor's **Info Panels** section (with the integration it's kept in Home Assistant, never in the dashboard). Without one, the card uses TVmaze and Wikipedia.

**"Play on this device" won't connect**
- You need Music Assistant 2.10 or newer.
- Leave the server URL blank, or point it at Sendspin's port **8927**, not Music Assistant's web port 8095. Over https, it must be https too.
- Stuck on "Home Assistant hasn't found this device yet"? Check the player is on and available in Music Assistant, or tap **Choose this device yourself…** in the speaker menu.
- It's only offered in a web browser such as Safari, not the Home Assistant app.

**"Can't browse Home Assistant Radio" in the Radio tab**
- Add the [Radio Browser](https://www.home-assistant.io/integrations/radio_browser/) integration under **Settings → Devices & Services**, then reopen the Radio tab.

**The keyboard shortcuts don't do anything**
- Tap the player once first: the keys only go to the player you last tapped.
- Check **Keyboard Shortcuts** is on in Appearance.
- Keys aren't used while you're typing in a box; press **Esc** to leave it.
- On an iPhone or iPad, the shortcuts need a keyboard attached.

**A HomePod under the Apple TV shows a song, or AirPlay, while you're watching**
- Link the TV to its speaker under **TV Speakers** in Player & Controls, so the speaker shows what the TV is playing as soon as it plays. Without a link, **Spot TV Sound** does it once it can tell (see [TV sound](#tv-sound)).

**The full-screen remote's volume does nothing**
- The volume goes to the speaker the Apple TV's sound plays on. Link it under **TV Speakers**, or set a **Volume Entity** on the TV's own page in the editor.

**Music Assistant required, on an Apple TV or a speaker outside Music Assistant**
- Pick a Music Assistant speaker in the banner at the top of the Library or a song's page ("Music plays on"). Songs played or queued from there go to that speaker.

**Where to Watch opens a website instead of the app**
- iOS opens the service's app when it's installed and signed in; otherwise its website opens. Some apps open on their home screen rather than the search.

**The card feels sluggish, or the iPhone gets warm**
- This can happen while several AI features run at once. Cached answers load almost instantly the next time. Full screen, the screensaver and Info Screens are made to rest when they're covered or the dashboard is hidden.

---

## Requirements

- Home Assistant 2025.8 or newer
- Music Assistant is optional, but needed for the library, queue, Made for You mixes and Play a Mood
- Queue Actions (mass_queue, from the Marketplace) is optional; with it the card uses Music Assistant's own queue, Radio Mode, playlists and resume
- An AI service set up in Home Assistant, for the AI features (optional)
- A free TMDB key, for more film and TV detail (optional)
- The Home Assistant Companion app for notifications (optional)

---

## Credits & Acknowledgements

- Music data from [Discogs](https://www.discogs.com) and [MusicBrainz](https://musicbrainz.org), cover art from the [Cover Art Archive](https://coverartarchive.org) and the iTunes Store, lyrics from [LRCLIB](https://lrclib.net), charts from Apple and [Deezer](https://www.deezer.com)
- Film and TV data from [TMDB](https://www.themoviedb.org), [TVmaze](https://www.tvmaze.com) (CC BY-SA) and the iTunes Store, where to watch from [JustWatch](https://www.justwatch.com) (through TMDB), facts from [Wikidata](https://www.wikidata.org), and bios and photos from [Wikipedia](https://www.wikipedia.org)
- Radio stations from [radio-browser.info](https://www.radio-browser.info) and audiobooks from [LibriVox](https://librivox.org)
- PDFs made with [jsPDF](https://github.com/parallax/jsPDF) and previewed with [PDF.js](https://mozilla.github.io/pdf.js/)
- The skins use the Silkscreen, VT323 and DSEG7 Classic fonts (SIL Open Font License 1.1), built into the card
- This product uses the TMDB API but is not endorsed or certified by TMDB
- The Home Assistant community, and everyone who tests, reports problems and suggests improvements
- My Loving Wife for her endless support ❤️

---

## License

Crow Media Player is proprietary software. See [LICENSE.md](LICENSE.md) for the terms.

---

## Support

If Crow Media Player is useful to you, please **star the repository** and share it with the community!

- Report problems or ask for features at [GitHub Issues](https://github.com/jamesmcginnis/crow-media-player/issues) (the editor's **Report a Problem** fills in the details for you)
- New versions are listed under [Releases](https://github.com/jamesmcginnis/crow-media-player/releases), and the Marketplace offers them as updates
- You can also [buy me a coffee](https://buymeacoffee.com/jamesmcginnis)
