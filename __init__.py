# Picard Sözler is a plugin that fetches lyrics from a public API.
# Copyright (C) 2024 Deniz Engin <dev@dilbil.im>
#
# This program is free software: you can redistribute it and/or modify it
# under the terms of the GNU General Public License as published by the
# Free Software Foundation, either version 3 of the License, or (at your
# option) any later version.
#
# This program is distributed in the hope that it will be useful, but
# WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General
# Public License for more details.
#
# You should have received a copy of the GNU General Public License along
# with this program. If not, see <https://www.gnu.org/licenses/>.

from functools import partial
import itertools
import json

from picard import log

PLUGIN_NAME = "Picard Sözler"  # used only for log prefixes now

_api = None  # set in enable()
_task_counter = itertools.count()


def log_debug(s):
    log.debug(f"{PLUGIN_NAME}: {s}")


def log_err(s):
    log.error(f"{PLUGIN_NAME}: {s}")


def _add_album_task(album, task_id, description):
    """Tell Picard the album has a pending background task so it waits
    for our lyrics response before finalizing. Returns True on success."""
    try:
        _api.add_album_task(album, task_id, description)
        return True
    except Exception as e:
        log_err(f"add_album_task failed: {e}")
        return False


def _complete_album_task(album, task_id):
    """Mark our background task as done so the album can finalize."""
    try:
        _api.complete_album_task(album, task_id)
        return
    except TypeError:
        pass
    except Exception as e:
        log_err(f"complete_album_task failed: {e}")
        return
    try:
        # Some builds may key tasks by id alone
        _api.complete_album_task(task_id)
    except Exception as e:
        log_err(f"complete_album_task fallback failed: {e}")


def process_response(album, metadata, task_id, data, reply, error):
    try:
        if error:
            log_debug("request errored (likely no match on lrclib)")
            return

        log_debug("starting to process")
        if isinstance(data, (bytes, bytearray, str)):
            response_data = json.loads(data)
        else:
            # Already-parsed JSON (dict), depending on webservice settings
            response_data = data
        log_debug(f"got response: {response_data}")

        if response_data.get("instrumental"):
            log_debug("instrumental track; skipping")
            lyrics = None
        else:
            lyrics = response_data.get("syncedLyrics") or response_data.get("plainLyrics")

        if lyrics is not None:
            metadata["lyrics"] = lyrics
    except Exception as e:
        log_err(f"api malformed response or parse error: {e}")
    finally:
        if task_id is not None:
            _complete_album_task(album, task_id)


def _resolve_album(obj):
    """Picard 3 passes the Track object to track metadata processors;
    Picard 2 passed the Album. Find the Album either way."""
    album = getattr(obj, "album", None)
    if album is not None:
        return album
    if hasattr(obj, "_requests"):
        return obj
    return None


def process_track(api, obj, metadata, track, release):
    album = _resolve_album(obj)
    if album is None:
        log_err(f"could not resolve album from {type(obj).__name__}; skipping")
        return

    try:
        (mins, secs) = map(int, metadata["~length"].split(":"))
        duration_secs = mins * 60 + secs
    except (ValueError, KeyError):
        duration_secs = 0

    title = metadata["title"]
    query = {
        "artist_name": metadata["albumartist"] or metadata["artist"],
        "album_name": metadata["album"],
        "track_name": title,
        "duration": duration_secs,
    }
    log_debug(f"trying to query with: {query}")

    task_id = f"sozler-lyrics-{next(_task_counter)}"
    if not _add_album_task(album, task_id, f"Fetching lyrics for {title}"):
        task_id = None  # fetch anyway, just without blocking finalization

    album.tagger.webservice.get_url(
        url="https://lrclib.net/api/get",
        handler=partial(process_response, album, metadata, task_id),
        queryargs=query,
    )


# ---- Picard 3 plugin entry points ----

def enable(api):
    global _api
    _api = api
    log_debug("plugin enabled")
    api.register_track_metadata_processor(process_track)


def disable():
    log_debug("plugin disabled")
