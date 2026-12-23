#!/usr/bin/env bash
set -eu
: "${BEATAPI_API_KEY:?Set BEATAPI_API_KEY}"
base=https://api.beatapi.io/v1
auth="Authorization: Bearer $BEATAPI_API_KEY"
if [ "$#" = 0 ]; then
  echo "Submitting one paid Lite task" >&2
  id=$(curl -fsS --max-time 30 -H "$auth" -H 'Content-Type: application/json' \
    -d '{"model":"veo-3.1","quality":"lite","resolution":"720p","aspect_ratio":"16:9","prompt":"A paper kite rises above a pine forest, slow tilt up."}' \
    "$base/videos/tasks" | jq -er '.data.id')
else
  id=$1
fi
[[ $id =~ ^[a-zA-Z0-9_-]+$ ]] || exit 1
echo "Task $id" >&2
for i in {1..90}; do
  result=$(curl -fsS --max-time 30 -H "$auth" "$base/tasks/$id")
  case "$(jq -er .data.status <<<"$result")" in
    succeeded) jq -er '.data.output.media[].url' <<<"$result"; exit 0 ;;
    queued|processing) sleep 10 ;;
    *) echo "Task $id stopped" >&2; exit 1 ;;
  esac
done
echo "Resume with bash example.sh $id" >&2
exit 2
