"""Upload one rendered Short to the Stick Happens channel with the channel's own OAuth token.

  python upload.py <spec.json> <video.mp4> <publishAt ISO UTC or 'now'>
Refuses to upload unless the token's channel title contains 'stick happens'. Appends history.json.
"""
import datetime as dt, json, os, sys, urllib.parse, urllib.request

def token():
    body = urllib.parse.urlencode({'client_id': os.environ['SH_YT_CLIENT_ID'], 'client_secret': os.environ['SH_YT_CLIENT_SECRET'],
                                   'refresh_token': os.environ['SH_YT_REFRESH_TOKEN'], 'grant_type': 'refresh_token'}).encode()
    return json.load(urllib.request.urlopen('https://oauth2.googleapis.com/token', body))['access_token']

def api(url, tok, data=None, method=None, headers=None):
    h = {'Authorization': 'Bearer ' + tok}
    h.update(headers or {})
    req = urllib.request.Request(url, data=data, headers=h, method=method)
    return urllib.request.urlopen(req, timeout=600)

def main(spec_path, video, when):
    spec = json.load(open(spec_path))
    tok = token()
    ch = json.load(api('https://www.googleapis.com/youtube/v3/channels?part=snippet&mine=true', tok))['items'][0]
    if 'stick happens' not in ch['snippet']['title'].lower():
        raise SystemExit('Wrong channel for this token: ' + ch['snippet']['title'])
    status = {'privacyStatus': 'public', 'selfDeclaredMadeForKids': False, 'containsSyntheticMedia': False}
    if when != 'now':
        at = dt.datetime.fromisoformat(when.replace('Z', '+00:00'))
        if at - dt.datetime.now(dt.timezone.utc) > dt.timedelta(minutes=20):
            status = {'privacyStatus': 'private', 'publishAt': at.strftime('%Y-%m-%dT%H:%M:%SZ'), 'selfDeclaredMadeForKids': False,
                      'containsSyntheticMedia': False}
    tags_ = spec.get('tags', [])[:15]
    try:   # 26 Dec: also what people search worldwide now
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import searched; tags_ = searched.plus(tags_, ['stickman comedy', 'stickman animation', 'funny animation shorts', 'funny shorts'])
    except Exception as e: print('own tags only:', e)
    meta = {'snippet': {'title': spec['title'][:100], 'description': spec['description'], 'tags': tags_,
                        'categoryId': '23', 'defaultLanguage': 'en', 'defaultAudioLanguage': 'en'}, 'status': status}
    size = os.path.getsize(video)
    r = api('https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status', tok,
            json.dumps(meta).encode(), 'POST', {'Content-Type': 'application/json; charset=UTF-8',
                                                 'X-Upload-Content-Type': 'video/mp4', 'X-Upload-Content-Length': str(size)})
    loc = r.headers['Location']
    res = json.load(api(loc, tok, open(video, 'rb').read(), 'PUT', {'Content-Type': 'video/mp4'}))
    vid = res['id']
    print('uploaded', vid, status.get('publishAt', 'public now'))
    H = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'history.json')
    h = json.load(open(H)) if os.path.exists(H) else []
    h.append({'id': spec['id'], 'title': spec['title'], 'videoId': vid, 'publishAt': status.get('publishAt'),
              'uploaded': dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds'), 'topic': spec.get('topic')})
    json.dump(h, open(H, 'w'), indent=1)

if __name__ == '__main__':
    main(*sys.argv[1:4])
