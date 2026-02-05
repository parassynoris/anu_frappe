#!/bin/bash
set -e
CONTAINER_NAME="frappe_backend_1"
APP_PATH="/home/frappe/frappe-bench/apps/synoris"
SITE_NAME="frontend.localhost"
BRANCH="dev"

echo "⚠️ Transitional deployment: updating synoris inside container"
echo "Container: $CONTAINER_NAME"
echo "Branch: $BRANCH"

docker exec -i $CONTAINER_NAME bash <<EOF
  set -e
  echo "📦 Navigating to synoris app"
  cd $APP_PATH

  echo "🔍 Fetching latest code"
  git fetch origin

  echo "🔁 Checking out branch"
  git checkout $BRANCH

  echo "⬇️ Pulling changes"
  git pull origin $BRANCH

  echo "🧱 Running migrations"
  bench --site $SITE_NAME migrate

  echo "🔄 Restarting processes"
  bench restart
EOF

echo "⚠️ Deployment completed (container state mutated)"
