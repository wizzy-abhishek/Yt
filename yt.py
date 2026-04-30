import webbrowser
import time
import sys
import os
import tempfile
import re

# ============================================================
#   🎬 YOUR YOUTUBE VIDEOS
# ============================================================

YOUTUBE_VIDEOS = [
    "https://youtu.be/XuIujNCX2GU",
    "https://youtu.be/1awHYSv7obE",
    "https://youtu.be/2DFfID7dwOQ",
    "https://youtu.be/sqeArIOmz2s",
    "https://youtu.be/JimO6zqLBqk",
    "https://youtu.be/eqbQDuUJ2e0",
    "https://youtu.be/wzQ9X_5yW60",
    "https://youtu.be/HpUkHucRV9I",
    "https://youtu.be/CAo0tOUAe9U",
    "https://youtu.be/DRWTA9suTEY",
    "https://youtu.be/mIr-st7HWHY",
    "https://youtu.be/MWGcjc9dpvQ",
    "https://youtu.be/ozJbInNQN2M",
    "https://youtu.be/MPn-q2NmVhU",
    "https://youtu.be/e62G1dN-9tk",
]

# ============================================================
#   ⚙️  SETTINGS
# ============================================================

DELAY_BETWEEN_VIDEOS = 3   # Seconds between opening each video tab


# ============================================================
#   🔧  HELPER: Extract YouTube Video ID
# ============================================================

def get_video_id(url):
    """Extract the video ID from any YouTube URL format."""
    patterns = [
        r"youtu\.be/([a-zA-Z0-9_-]{11})",
        r"youtube\.com/watch\?v=([a-zA-Z0-9_-]{11})",
        r"youtube\.com/embed/([a-zA-Z0-9_-]{11})",
    ]
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)
    return None


# ============================================================
#   🌐  AUTOPLAY: Open via local HTML with iframe embed
# ============================================================

def open_with_autoplay(url, index, total):
    """Create a local HTML file with YouTube embed + autoplay and open it."""
    video_id = get_video_id(url)
    if not video_id:
        print(f"  Could not extract video ID from: {url}")
        return

    embed_url = f"https://www.youtube.com/embed/{video_id}?autoplay=1&mute=0"

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>Video {index} of {total}</title>
  <style>
    * {{ margin: 0; padding: 0; box-sizing: border-box; }}
    body {{
      background: #0f0f0f;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      height: 100vh;
      font-family: 'Segoe UI', sans-serif;
      color: #fff;
    }}
    .label {{
      margin-bottom: 14px;
      font-size: 14px;
      color: #aaa;
      letter-spacing: 1px;
    }}
    iframe {{
      width: 90vw;
      height: 80vh;
      border: none;
      border-radius: 10px;
      box-shadow: 0 0 40px rgba(255,0,0,0.3);
    }}
  </style>
</head>
<body>
  <div class="label">Video {index} of {total} | {video_id}</div>
  <iframe
    src="{embed_url}"
    allow="autoplay; encrypted-media; fullscreen"
    allowfullscreen>
  </iframe>
</body>
</html>"""

    tmp = tempfile.NamedTemporaryFile(
        delete=False, suffix=".html", mode="w", encoding="utf-8"
    )
    tmp.write(html_content)
    tmp.close()

    print(f"  [{index}/{total}] Auto-playing: {url}")
    webbrowser.open(f"file:///{tmp.name}")


# ============================================================
#   📂  PLAYLIST PAGE: All videos in one scrollable page
# ============================================================

def open_playlist_page(videos):
    """Create a local HTML playlist page with all videos embedded."""
    cards = ""
    for i, url in enumerate(videos, start=1):
        video_id = get_video_id(url)
        if not video_id:
            continue
        embed_url = f"https://www.youtube.com/embed/{video_id}?autoplay=0"
        cards += f"""
        <div class="card">
          <div class="card-label">#{i}</div>
          <iframe src="{embed_url}"
            allow="autoplay; encrypted-media; fullscreen"
            allowfullscreen>
          </iframe>
        </div>"""

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <title>My YouTube Playlist ({len(videos)} videos)</title>
  <style>
    * {{ margin: 0; padding: 0; box-sizing: border-box; }}
    body {{
      background: #0f0f0f;
      font-family: 'Segoe UI', sans-serif;
      color: #fff;
      padding: 30px 20px;
    }}
    h1 {{
      text-align: center;
      font-size: 22px;
      color: #ff4444;
      margin-bottom: 30px;
      letter-spacing: 2px;
    }}
    .grid {{
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(480px, 1fr));
      gap: 24px;
      max-width: 1400px;
      margin: 0 auto;
    }}
    .card {{
      background: #1a1a1a;
      border-radius: 10px;
      overflow: hidden;
      padding: 10px;
      box-shadow: 0 4px 20px rgba(0,0,0,0.5);
    }}
    .card-label {{
      font-size: 12px;
      color: #888;
      margin-bottom: 8px;
      padding-left: 4px;
    }}
    iframe {{
      width: 100%;
      height: 270px;
      border: none;
      border-radius: 6px;
    }}
  </style>
</head>
<body>
  <h1>MY YOUTUBE PLAYLIST - {len(videos)} VIDEOS</h1>
  <div class="grid">{cards}
  </div>
</body>
</html>"""

    tmp = tempfile.NamedTemporaryFile(
        delete=False, suffix=".html", mode="w", encoding="utf-8"
    )
    tmp.write(html_content)
    tmp.close()

    print(f"\nOpening playlist page with all {len(videos)} videos...")
    webbrowser.open(f"file:///{tmp.name}")
    print("Playlist page opened! Click any video to play.")


# ============================================================
#   🚀  OPEN MODES
# ============================================================

def run_all_at_once(videos):
    total = len(videos)
    print(f"\nOpening all {total} videos with autoplay...\n")
    for i, url in enumerate(videos, start=1):
        open_with_autoplay(url, i, total)
        time.sleep(0.8)
    print(f"\nAll {total} videos opened!")


def run_one_by_one(videos):
    total = len(videos)
    print(f"\nOpening {total} videos one by one (delay: {DELAY_BETWEEN_VIDEOS}s)...\n")
    for i, url in enumerate(videos, start=1):
        open_with_autoplay(url, i, total)
        if i < total:
            print(f"     Next video in {DELAY_BETWEEN_VIDEOS} seconds...")
            time.sleep(DELAY_BETWEEN_VIDEOS)
    print(f"\nDone! All {total} videos opened.")


# ============================================================
#   📋  MENU
# ============================================================

def show_menu(videos):
    while True:
        print("\n" + "=" * 55)
        print("         YouTube Auto-Player")
        print("=" * 55)
        print(f"  Total videos: {len(videos)}")
        print("=" * 55)
        print("  [1] Open ALL videos at once (autoplay)")
        print("  [2] Open videos one by one (autoplay)")
        print("  [3] Open a SPECIFIC video (autoplay)")
        print("  [4] Open PLAYLIST page (all in one tab)")
        print("  [5] List all video URLs")
        print("  [6] Exit")
        print("=" * 55)

        choice = input("  Enter your choice (1-6): ").strip()

        if choice == "1":
            run_all_at_once(videos)

        elif choice == "2":
            run_one_by_one(videos)

        elif choice == "3":
            for i, url in enumerate(videos, start=1):
                print(f"    {i:2}. {url}")
            try:
                num = int(input(f"\n  Enter video number (1-{len(videos)}): ").strip())
                if 1 <= num <= len(videos):
                    open_with_autoplay(videos[num - 1], num, len(videos))
                    print("  Video opened with autoplay!")
                else:
                    print(f"  Please enter a number between 1 and {len(videos)}.")
            except ValueError:
                print("  Invalid input.")

        elif choice == "4":
            open_playlist_page(videos)

        elif choice == "5":
            print(f"\n  All {len(videos)} videos:")
            for i, url in enumerate(videos, start=1):
                print(f"    {i:2}. {url}")

        elif choice == "6":
            print("\n  Goodbye!\n")
            sys.exit(0)

        else:
            print("  Invalid choice. Enter 1 to 6.")


# ============================================================
#   ENTRY POINT
# ============================================================

if __name__ == "__main__":
    if not YOUTUBE_VIDEOS:
        print("No videos found!")
        sys.exit(1)
    show_menu(YOUTUBE_VIDEOS)