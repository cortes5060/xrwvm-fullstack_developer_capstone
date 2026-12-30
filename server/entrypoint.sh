#!/bin/sh
set -e
python manage.py makemigrations djangoapp --noinput
python manage.py migrate --noinput
python manage.py collectstatic --noinput
exec "$@"
