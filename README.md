# Google Flow API Alternative powered by Veo 3.1

[Explore the Veo 3.1 API](https://beatapi.io/veo-3.1-api) · [Veo 3.1 prompt gallery](https://github.com/BeatAPI/awesome-veo-3-1-prompts) · [Google Flow API guide](https://beatapi.io/blog/google-flow-api) · [Request fields](https://beatapi.io/docs/api-reference/video-api/veo-3-1)

Node.js, Python and cURL for Veo 3.1 API tasks. One BeatAPI key covers the workflow. Google Flow has no public API. This independent integration uses BeatAPI REST endpoints without Google subscription cookies, browser automation or a Google Cloud billing account.

[Read the Veo 3.1 pricing guide on GitBook](https://wmhub.gitbook.io/beatapi/model-guides/google-flow-api-veo-3-1-alternative-guide) · [Preview episode 13 on Spotify](https://open.spotify.com/embed/episode/6pMTWzcyttHGy3IdKzak3k)

<a href="https://www.youtube.com/watch?v=BYhIfQ7870c"><img src="https://i.ytimg.com/vi/BYhIfQ7870c/maxresdefault.jpg" width="360" alt="Watch the Veo 3.1 Lite and Fast pricing walkthrough on YouTube (3 minutes 40 seconds)"></a>

[English](https://www.youtube.com/watch?v=BYhIfQ7870c) · [日本語](https://www.youtube.com/watch?v=Tl0ujaJB6yU) · [한국어](https://www.youtube.com/watch?v=6CG5aGpVqLs) · [Русский](https://www.youtube.com/watch?v=M7_XR5pS-v8)

## Budget an eight-second shot

Native audio is included. Prices in USD per clip, checked [December 23, 2026](https://api.beatapi.io/v1/pricing).

| Tier | 720p | 1080p | 4K | 10 clips at 1080p | Vertex AI comparison for 10 |
|---|---:|---:|---:|---:|---:|
| Lite | $0.15 | $0.25 | $0.75 | $2.50 | $6.40 (60.9% less on BeatAPI) |
| Fast | $0.30 | $0.40 | $0.90 | $4.00 | $9.60 (58.3% less on BeatAPI) |

[Comparison assumptions](https://beatapi.io/blog/google-flow-api) exclude image generation. Failed Veo tasks receive a full automatic refund. A local timeout can leave a billable job running. Save the task ID before polling.

## Make one clip

Choose one example. Each submission is billable. Set `BEATAPI_API_KEY` in your server environment. Never put it in source control.

### Node.js 22+

Install with `npm install @beatapi/google-flow-api`. Save as `shot.mjs` and run `node shot.mjs`.

```js
import { estimate, video, wait } from '@beatapi/google-flow-api';
console.log(estimate('lite', '720p', 1)); // offline
const job = await video({prompt:'A paper kite rises above a pine forest, slow tilt up.', quality:'lite', resolution:'720p'});
console.log(job.id);
console.log(await wait(job.id));
```

### Python 3.10+

From this checkout run `python -m pip install .` and then run the following script.

```python
from beatapi_google_flow import video, wait

job = video("A paper kite rises above a pine forest, slow tilt up.", "lite", "720p")
print(job["id"], flush=True)
print(wait(job["id"]))
```

### cURL with Bash and jq

Run `bash example.sh` from this checkout. To resume, supply the existing ID as the first argument. [Full cURL script](./example.sh) · [Agent skill](./SKILL.md)

For image-to-video, pass a public HTTPS URL as `frame`. Both clients send `images: [frame]`. For raw requests use model `veo-3.1`, omit duration and specify quality explicitly. The API defaults to Fast while these clients default to Lite.

## Engineering guides

- [Submit and poll a clip with cURL or Python](https://dev.to/beatapi_io/google-flow-api-alternative-run-veo-31-lite-fast-over-rest-at-up-to-609-off-vertex-ai-hk0) on DEV
- [Handle retries with an idempotent TypeScript worker](https://vogueai.hashnode.dev/veo-3-1-async-video-api-architecture-handling-vertex-ai-429-quotas-http-410-deprecation-and-idempotent-typescript-workers) on Hashnode
- [Compare the cost of ten 1080p clips](https://beatapi.substack.com/p/google-flow-api-alternative-a-practical) on Substack

## Local verification

Run `npm test` and `python -m unittest discover -s tests`. No paid rendering is required.

## Video examples

[Veo 3.1 Prompts & Google Flow Video Prompts](https://github.com/BeatAPI/awesome-veo-3-1-prompts) features 220 community video cases, including 40 with creator prompt excerpts.

MIT license.
