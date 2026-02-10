#!/usr/bin/env bash
set -o errexit

pip install -r requirements.txt

python manage.py collectstatic --noinput
python manage.py migrate

# أوامر الترجمة (ستعمل على Render لأن لديهم gettext)
python manage.py makemessages -l en -l es -l fr
python manage.py compilemessages