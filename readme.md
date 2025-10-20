```md
# minishazam


Mini Shazam — an educational audio fingerprinting package with noise-tolerant preprocessing and a small CLI.


## Install


```bash
python -m pip install .
```


## Usage


Add a song to the DB:


```bash
minishazam add "Song Name" path/to/song.mp3
```


Match a clip:


```bash
minishazam match path/to/clip.mp3
```


Options:
- `--amp-min` — amplitude threshold for peak picking (dB)
- `--no-preemphasis` — disable pre-emphasis filter




## Notes
- This is educational. It simplifies many production details used by commercial systems.
- For best results, add full songs to DB and match short clips.
```


---


# End of package scaffold


Created: mini-shazam pro package scaffold with noise tolerance, SQLite DB, CLI, and packaging files.