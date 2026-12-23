---
name: google-flow-api
description: Estimate or create eight-second Veo 3.1 Lite or Fast clips via BeatAPI, and resume an existing task.
---

[Choose a tier](https://beatapi.io/veo-3.1-api) · [Google Flow API alternative](https://beatapi.io/blog/google-flow-api)

1. Confirm the requested shot, tier and resolution. Read current prices from https://api.beatapi.io/v1/pricing and quote the clip count and total. No public Google Flow endpoint is used.
2. Require explicit approval before any billable POST. Keep BEATAPI_API_KEY in the environment. Never echo it or ask for it in chat.
3. For one Lite 720p clip, edit the prompt in example.sh and run it with Bash and jq. For other tiers use video() from index.mjs with explicit quality and resolution. Do not send duration.
4. Save data.id. Poll GET /v1/tasks/{id}. On timeout, resume with bash example.sh followed by the ID. Never replay an uncertain POST.
5. Return output.media URLs privately on success. Report a failure without leaking headers or credentials.
