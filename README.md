# Picard Sözler

A lyrics fetcher plugin for **MusicBrainz Picard 3** that automatically downloads synced and plain lyrics from the free [lrclib.net](https://lrclib.net) API.

## Features

- 🎵 Fetches both **synced lyrics** (with timestamps) and plain lyrics
- 🔓 No registration or API keys required
- 📝 Automatically embeds lyrics into your music files (FLAC, MP3, etc.)
- ⚡ Works with Picard 3+ on macOS (Intel and ARM/Apple Silicon), Linux, and Windows

## Installation

### For Picard 3.x

1. **Clone this repository to your plugins directory:**
   
   ```bash
   git clone https://github.com/breechlock/picard-sozler.git \
     ~/Library/Application\ Support/MusicBrainz/Picard/plugins3/picard-sozler
   ```

   Or on Linux:
   ```bash
   git clone https://github.com/breechlock/picard-sozler.git \
     ~/.config/MusicBrainz/Picard/plugins/picard-sozler
   ```

   Or on Windows:
   ```bash
   git clone https://github.com/breechlock/picard-sozler.git \
     "%AppData%\MusicBrainz\Picard\plugins\picard-sozler"
   ```

2. **Restart Picard.**

3. **Verify the plugin loaded:**
   - Go to **Picard > Options > Plugins**
   - Look for "Picard Sözler" in the list (may show as "UNREGISTERED" — that's normal for local plugins)

4. **Start tagging!**
   - Add an album to Picard and save it
   - The plugin will automatically fetch lyrics for each track
   - Save the album; lyrics will be embedded in the music files

## How It Works

When you tag an album in Picard:

1. For each track, the plugin queries [lrclib.net](https://lrclib.net) with the artist name, album name, song title, and duration
2. If a match is found, lrclib returns synced lyrics (with timestamps like `[00:45.00]`) or plain lyrics
3. The lyrics are written directly into your music file's metadata
4. When you play the file in any player that supports lyrics, they display in sync with the music

## Requirements

- **Picard 3.0 or later** (this is a Picard 3 plugin; it will not work with Picard 2)
- An internet connection (to query lrclib.net)
- macOS 10.13+, Linux, or Windows 10+

## Note on FLAC Files

FLAC (Free Lossless Audio Codec) is a high-quality audio format that Apple Music doesn't support natively. This plugin is particularly useful for tagging FLAC libraries with lyrics, which can then be read by music players like [Audacious](https://audacious-media-player.org/), [foobar2000](https://www.foobar2000.org/), or on iOS via [Maroofy](https://maroofy.app/) or similar apps.

## Troubleshooting

**"Plugin shows as UNREGISTERED"**
- This is normal for local plugins cloned from GitHub. The plugin still works fine.

**No lyrics appearing after saving**
- Check Picard's debug log (Options > Log Verbosity > Debug)
- Look for "Picard Sözler: trying to query with..."
- If nothing appears, the album may not have refreshed; try pressing **Cmd+R** (macOS) or **Ctrl+R** (Linux/Windows) on the album

**Only some tracks got lyrics**
- lrclib.net has community-sourced lyrics; not every song may have been submitted yet
- Instrumental tracks are automatically skipped
- Check [lrclib.net](https://lrclib.net) directly to see if the lyrics exist in their database

## API Rate Limiting

lrclib.net limits requests to approximately 1 per second per host. A 6-track album will take roughly 10–15 seconds to fetch all lyrics.

## License

GNU General Public License v3.0 or later — see [LICENSE](LICENSE) file for details.

## Credits

- Original Picard v2 plugin by [Deniz Engin](https://github.com/protodeniz)
- Picard 3 port and ongoing maintenance

## Contributing

Found a bug? Have a suggestion? Open an issue or submit a pull request!

## Acknowledgments

- [lrclib.net](https://lrclib.net) for the free, public lyrics API
- [MusicBrainz Picard](https://picard.musicbrainz.org/) for the incredible music tagger
