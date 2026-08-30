mv .env ../
set -a && source .env_ocode && set +a
opencode

echo "Running opencode db query..."
result=$(opencode db 'select session_id, url, time_created, time_updated from session_share' --format json)
echo "$result"

mv ../.env ./