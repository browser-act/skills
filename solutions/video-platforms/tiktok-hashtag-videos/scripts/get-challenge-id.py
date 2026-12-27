import argparse
import json
import re
import sys
from urllib.parse import quote

HASHTAG_RE = re.compile(r'\w+')


def main():
    sys.stdout.reconfigure(encoding='utf-8', newline='\n')
    parser = argparse.ArgumentParser()
    parser.add_argument('hashtag')  # hashtag name without #
    args = parser.parse_args()

    if HASHTAG_RE.fullmatch(args.hashtag) is None:
        print(
            'error: hashtag must contain only letters, digits, or underscores (Unicode word characters)',
            file=sys.stderr,
        )
        sys.exit(2)

    hashtag_url = quote(args.hashtag, safe='')
    hashtag_js = json.dumps(args.hashtag)

    js = f"""(async () => {{
  try {{
    const r = await fetch('/api/challenge/detail/?challengeName={hashtag_url}&aid=1988&app_language=en&app_name=tiktok_web&device_platform=web_pc', {{credentials: 'include'}});
    const d = await r.json();
    const c = d.challengeInfo && d.challengeInfo.challenge;
    if (!c) return JSON.stringify({{error: true, message: 'challenge not found for: ' + {hashtag_js}}});
    return JSON.stringify({{
      id: c.id,
      title: c.title,
      videoCount: d.challengeInfo.statsV2 && d.challengeInfo.statsV2.videoCount,
      viewCount: d.challengeInfo.statsV2 && d.challengeInfo.statsV2.viewCount
    }});
  }} catch(e) {{
    return JSON.stringify({{error: true, message: e.message}});
  }}
}})()"""
    print(js)


if __name__ == '__main__':
    main()
