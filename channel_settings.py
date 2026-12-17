"""Reads the Stick Happens channel settings and fixes the basics (owner 17 Dec: "youtube ki setting b dekhna sab okay hai")."""
import json, os, urllib.parse, urllib.request
from upload import token, api
DESC = ("Life is weird. Stick Happens. \U0001F605\n\n"
        "Short, funny stickman skits about the stuff everyone goes through: annoying alarms, group projects, bosses, "
        "battery at 1%, \"one more episode\", diets that start tomorrow, and whatever the internet is laughing about today.\n\n"
        "New stickman comedy Shorts every day.\nSubscribe so you don't miss tomorrow's skit!\n\n"
        "All characters, jokes and animation are original.")
KEYS = ('stickman "stickman comedy" "stick figure animation" "funny shorts" "comedy shorts" relatable "relatable memes" '
        '"funny animation" "cartoon comedy" skits "comedy skits" "daily comedy" "school memes" "office humor" "funny videos" '
        '"animated shorts" "stick happens"')
tok = token()
c = json.load(api('https://www.googleapis.com/youtube/v3/channels?part=snippet,brandingSettings,status,statistics&mine=true', tok))['items'][0]
b, s, st = c.get('brandingSettings', {}), c.get('status', {}), c.get('snippet', {})
print('BEFORE title:', st.get('title'), '| handle:', st.get('customUrl'), '| country:', b.get('channel', {}).get('country'))
print('BEFORE description set:', bool(b.get('channel', {}).get('description')), '| keywords set:', bool(b.get('channel', {}).get('keywords')))
print('BEFORE madeForKids:', s.get('madeForKids'), '| selfDeclared:', s.get('selfDeclaredMadeForKids'), '| privacy:', s.get('privacyStatus'),
      '| longUploads:', s.get('longUploadsStatus'), '| linked:', s.get('isLinked'))
print('banner set:', bool(b.get('image', {}).get('bannerExternalUrl')), '| avatar:', (st.get('thumbnails', {}).get('default', {}) or {}).get('url', '')[:60])
ch = dict(b.get('channel', {}))
ch.update({'title': st.get('title'), 'description': DESC, 'keywords': KEYS, 'country': 'US', 'defaultLanguage': 'en'})
ch.pop('unsubscribedTrailer', None) if not ch.get('unsubscribedTrailer') else None
body = {'id': c['id'], 'brandingSettings': {'channel': ch}}
try:
    api('https://www.googleapis.com/youtube/v3/channels?part=brandingSettings', tok, json.dumps(body).encode(), 'PUT', {'Content-Type': 'application/json'})
    print('SET description, keywords, country=US, language=en')
except urllib.error.HTTPError as e:
    print('branding update error', e.code, e.read().decode()[:300])
try:
    api('https://www.googleapis.com/youtube/v3/channels?part=status', tok,
        json.dumps({'id': c['id'], 'status': {'selfDeclaredMadeForKids': False}}).encode(), 'PUT', {'Content-Type': 'application/json'})
    print('SET not made for kids')
except urllib.error.HTTPError as e:
    print('status update error', e.code, e.read().decode()[:300])
c = json.load(api('https://www.googleapis.com/youtube/v3/channels?part=brandingSettings,status&mine=true', tok))['items'][0]
print('AFTER country:', c['brandingSettings']['channel'].get('country'), '| lang:', c['brandingSettings']['channel'].get('defaultLanguage'),
      '| selfDeclaredMadeForKids:', c['status'].get('selfDeclaredMadeForKids'), '| desc ok:', c['brandingSettings']['channel'].get('description','')[:30])
