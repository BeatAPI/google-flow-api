"""BeatAPI Veo 3.1 task client. Python 3.10+, no dependencies."""
import json
import os
import re
import time
from urllib import request, error, parse


class NoRedirect(request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def _call(path, body=None):
    key = os.environ.get("BEATAPI_API_KEY")
    if not key:
        raise RuntimeError("Set BEATAPI_API_KEY on the server")
    req = request.Request("https://api.beatapi.io/v1/" + path,
                          data=json.dumps(body).encode() if body else None,
                          headers={"Authorization": "Bearer " + key,
                                   "Content-Type": "application/json"})
    try:
        with request.build_opener(NoRedirect).open(req, timeout=30) as res:
            return json.load(res)["data"]
    except error.HTTPError as exc:
        raise RuntimeError(f"BeatAPI HTTP {exc.code}") from None


def video(prompt, quality="lite", resolution="720p", frame=None):
    if quality not in ("lite", "fast") or resolution not in ("720p", "1080p", "4K"):
        raise ValueError("Unsupported tier or resolution")
    if not prompt.strip():
        raise ValueError("Empty prompt")
    body = dict(model="veo-3.1", prompt=prompt, quality=quality,
                resolution=resolution, aspect_ratio="16:9")
    if frame:
        if not frame.startswith("https://") or not parse.urlparse(frame).hostname:
            raise ValueError("Use an HTTPS image URL")
        body["images"] = [frame]
    return _call("videos/tasks", body)


def task(task_id):
    if not re.fullmatch(r"[a-zA-Z0-9_-]+", task_id):
        raise ValueError("Invalid task ID")
    return _call("tasks/" + task_id)


def wait(task_id):
    for _ in range(90):
        data = task(task_id)
        if data["status"] == "succeeded":
            return data["output"]["media"]
        if data["status"] not in ("queued", "processing"):
            raise RuntimeError(f"Task {task_id}: {data['status']}")
        time.sleep(min(60, max(5, data.get("poll_after_seconds") or 8)))
    raise TimeoutError("Resume polling task " + task_id)
