"""Stick Happens: render one queued skit spec to an MP4 (and optionally upload it).

  python make.py queue/<date>/<n>.json out/<name>.mp4
Spec: {id, title, description, tags[], slot, skit: <stickman engine skit JSON>}.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'engine'))
import render  # noqa: E402
import scenes  # noqa: E402,F401  (extra locations)


def main(spec_path, out):
    spec = json.load(open(spec_path))
    sk = dict(spec['skit'])
    sk.setdefault('voice', 'free')
    sk.pop('handle', None)            # no @handle watermark
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    tmp = os.path.join(os.path.dirname(os.path.abspath(out)), spec['id'] + '.skit.json')
    json.dump(sk, open(tmp, 'w'))
    sys.argv = ['render.py', tmp, '--out', out]
    render.main()


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
