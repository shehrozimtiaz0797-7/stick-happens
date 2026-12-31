# stick-happens
Stick Happens: daily original stickman comedy Shorts (English), made with code

## Style log
**31 Dec 2026: "right now" skits, test on 1, 2 and 3 January**
- Why: the videos of 25 to 29 December have a median of about 260 views, those of 18 to 24 December about 1,020.
- Inside those days, skits about a plan, a resolution, New Year or the calendar have a median of about 135 (8 videos); skits where somebody does something silly right now have about 750 (12 videos). Small numbers, so it is a test and not a proof.
- Test: 2 of the 4 slots a day are "right now" skits, 2 stay as before. 1 and 3 January: slots 0 and 2 are "now"; 2 January: slots 1 and 3. Every video in growth.json gets "kind": "now" or "mix". Same places, characters, voices, times and number of videos.
- Judged about 5 January by views at 48 hours (growth/styles.json in empire-maps-pipeline). Until then the split goes on, with "now" in slots 0 and 2 on odd days, 1 and 3 on even days.

**31 Dec 2026: never two videos in one slot**
- On 30 December the channel got 7 videos: the GitHub schedule started after midnight UTC, so "tomorrow" was one day too far. daily.yml now works out the right day when it starts late, and skips a slot that already has a video.
