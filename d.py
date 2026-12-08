# -*- coding: utf-8 -*-
from flask import Flask, render_template_string, send_from_directory, abort
import os

app = Flask(__name__)
BASE_DIR = r"C:\Users\CCCo\Desktop\پاپا"

HTML = r"""
<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>پاپا مریض نشو</title>
<style>
    * { margin: 0; padding: 0; box-sizing: border-box; }
    body {
        font-family: 'Vazirmatn', Tahoma, sans-serif;
        height: 100vh; overflow: hidden;
        position: relative; background: #000;
    }
    #bgVideo {
        position: fixed; top: 0; left: 0;
        width: 100%; height: 100%;
        object-fit: cover; z-index: -2; opacity: 0.6;
    }
    .overlay {
        position: fixed; top: 0; left: 0;
        width: 100%; height: 100%;
        background: rgba(0,0,0,0.35); z-index: -1;
    }

    /* عنوان تایپ‌شونده */
    .header {
        text-align: center;
        padding-top: 60px;
        z-index: 10;
        position: relative;
    }

    .typewriter {
        display: inline-block;
        color: #fff;
        font-size: 3.5rem;
        font-weight: bold;
        text-shadow: 0 0 20px rgba(255,100,100,0.9), 2px 2px 8px rgba(0,0,0,0.8);
        min-height: 1.4em;
        direction: rtl;
    }

    .cursor {
        display: inline-block;
        width: 3px;
        height: 1em;
        background: #f5b800;
        margin-right: 5px;
        vertical-align: middle;
        animation: blink 0.8s step-end infinite;
        box-shadow: 0 0 10px #f5b800;
    }

    @keyframes blink {
        0%, 100% { opacity: 1; }
        50%      { opacity: 0; }
    }

    /* استیکر غمگین */
    .sad-sticker {
        position: fixed; bottom: 60px; left: 50%;
        transform: translateX(-50%); z-index: 10;
    }
    .sad-face {
        width: 140px; height: 140px;
        background: radial-gradient(circle at 35% 30%, #ffe066, #f5b800);
        border-radius: 50%; position: relative;
        box-shadow: 0 0 30px rgba(255,200,0,0.6), inset -8px -8px 20px rgba(180,130,0,0.5);
        animation: float 3s ease-in-out infinite;
    }
    @keyframes float {
        0%,100% { transform: translateY(0); }
        50%     { transform: translateY(-10px); }
    }
    .eye { width: 18px; height: 24px; background: #333; border-radius: 50%; position: absolute; top: 42px; }
    .eye.left { left: 35px; }
    .eye.right { right: 35px; }
    .mouth {
        width: 50px; height: 25px; border: 4px solid #333;
        border-top: none; border-radius: 0 0 50px 50px;
        position: absolute; bottom: 32px; left: 50%;
        transform: translateX(-50%) rotate(180deg);
    }
    .tear {
        position: absolute; width: 14px; height: 20px;
        background: linear-gradient(to bottom, #aee6ff, #4db8ff);
        border-radius: 50% 50% 50% 50% / 60% 60% 40% 40%;
        top: 65px; left: 42px; opacity: 0;
        animation: drop 2.5s ease-in infinite;
        box-shadow: 0 0 8px rgba(100,200,255,0.8);
    }
    .tear.second { left: auto; right: 42px; animation-delay: 1.2s; }
    @keyframes drop {
        0%   { opacity: 0; transform: translateY(0) scale(0.6); }
        20%  { opacity: 1; transform: translateY(5px) scale(1); }
        100% { opacity: 0; transform: translateY(70px) scale(0.8); }
    }

    /* منوی پاپا */
    #menuBtn {
        position: fixed; top: 20px; left: 20px; z-index: 30;
        padding: 12px 24px;
        background: linear-gradient(135deg, #ff6b6b, #f5b800);
        color: #fff; border: none; border-radius: 30px;
        font-family: inherit; font-size: 1.1rem; font-weight: bold;
        cursor: pointer; box-shadow: 0 4px 20px rgba(255,107,107,0.6);
        transition: 0.3s;
    }
    #menuBtn:hover { transform: scale(1.05); box-shadow: 0 6px 25px rgba(255,107,107,0.9); }

    #photoPanel {
        position: fixed; top: 75px; left: 20px; z-index: 30;
        background: rgba(20,20,20,0.95); border-radius: 15px;
        padding: 15px; box-shadow: 0 10px 30px rgba(0,0,0,0.5);
        display: none; border: 1px solid rgba(255,200,0,0.3);
    }
    #photoPanel.open { display: block; }

    .photo-grid { display: flex; gap: 12px; flex-wrap: wrap; justify-content: center; }

    .photo-item {
        width: 140px; height: 140px; border-radius: 12px; overflow: hidden;
        cursor: pointer; border: 3px solid transparent; transition: 0.3s;
        position: relative; background: #222;
    }
    .photo-item:hover {
        border-color: #f5b800; transform: scale(1.05);
        box-shadow: 0 0 20px rgba(245,184,0,0.7);
    }
    .photo-item img { width: 100%; height: 100%; object-fit: cover; display: block; }
    .photo-item .label {
        position: absolute; bottom: 0; left: 0; right: 0;
        background: linear-gradient(transparent, rgba(0,0,0,0.85));
        color: #fff; padding: 15px 8px 6px; font-size: 0.85rem; text-align: center;
    }
    .photo-item.missing {
        display: flex; align-items: center; justify-content: center;
        color: #666; font-size: 0.8rem; text-align: center; padding: 10px;
    }

    #lightbox {
        position: fixed; top: 0; left: 0; width: 100%; height: 100%;
        background: rgba(0,0,0,0.92); z-index: 100; display: none;
        align-items: center; justify-content: center; flex-direction: column; padding: 20px;
    }
    #lightbox.open { display: flex; }
    #lightbox img {
        max-width: 90%; max-height: 80vh; border-radius: 15px;
        box-shadow: 0 0 60px rgba(255,200,0,0.5);
        animation: zoomIn 0.3s ease;
    }
    @keyframes zoomIn {
        from { transform: scale(0.7); opacity: 0; }
        to   { transform: scale(1); opacity: 1; }
    }
    #lightbox .caption {
        color: #fff; margin-top: 20px; font-size: 1.3rem;
        text-shadow: 0 0 15px rgba(255,200,0,0.8);
    }
    #lightbox .closeBtn {
        position: absolute; top: 20px; right: 20px;
        background: rgba(255,255,255,0.15); color: #fff;
        border: none; width: 45px; height: 45px; border-radius: 50%;
        font-size: 1.5rem; cursor: pointer; transition: 0.3s;
    }
    #lightbox .closeBtn:hover { background: rgba(255,255,255,0.3); transform: rotate(90deg); }

    #soundBtn {
        position: fixed; top: 20px; right: 20px; z-index: 20;
        padding: 12px 20px; background: rgba(255,255,255,0.95);
        border: none; border-radius: 30px; font-family: inherit; font-size: 1rem;
        cursor: pointer; box-shadow: 0 4px 15px rgba(0,0,0,0.3);
        display: none;
    }
</style>
</head>
<body>

    <video id="bgVideo" autoplay loop muted playsinline disablepictureinpicture preload="auto">
        <source src="/media/video" type="video/mp4">
    </video>

    <div class="overlay"></div>

    <audio id="bgMusic" loop preload="auto" autoplay>
        <source src="/media/audio" type="audio/mp4">
    </audio>

    <button id="menuBtn">🖼️ منوی پاپا</button>

    <div id="photoPanel">
        <div class="photo-grid">
            <div class="photo-item" data-photo="پاپا2">
                <img src="/media/photo?name=پاپا2" alt="پاپا ۲"
                     onerror="this.parentElement.classList.add('missing'); this.parentElement.innerHTML='<div class=label>پاپا ۲<br>(پیدا نشد)</div>';">
                <div class="label">پاپا ۲</div>
            </div>
            <div class="photo-item" data-photo="پاپا3">
                <img src="/media/photo?name=پاپا3" alt="پاپا ۳"
                     onerror="this.parentElement.classList.add('missing'); this.parentElement.innerHTML='<div class=label>پاپا ۳<br>(پیدا نشد)</div>';">
                <div class="label">پاپا ۳</div>
            </div>
            <div class="photo-item" data-photo="پاپا4">
                <img src="/media/photo?name=پاپا4" alt="پاپا ۴"
                     onerror="this.parentElement.classList.add('missing'); this.parentElement.innerHTML='<div class=label>پاپا ۴<br>(پیدا نشد)</div>';">
                <div class="label">پاپا ۴</div>
            </div>
        </div>
    </div>

    <div id="lightbox">
        <button class="closeBtn" onclick="closeLightbox()">✕</button>
        <img id="lightboxImg" src="" alt="">
        <div class="caption" id="lightboxCaption"></div>
    </div>

    <button id="soundBtn">🔊 پخش آهنگ</button>

    <header class="header">
        <div class="typewriter">
            <span id="typeText"></span><span class="cursor"></span>
        </div>
    </header>

    <div class="sad-sticker">
        <div class="sad-face">
            <div class="eye left"></div>
            <div class="eye right"></div>
            <div class="mouth"></div>
            <div class="tear"></div>
            <div class="tear second"></div>
        </div>
    </div>

<script>
    const video = document.getElementById('bgVideo');
    const music = document.getElementById('bgMusic');
    const btn   = document.getElementById('soundBtn');
    const menuBtn   = document.getElementById('menuBtn');
    const photoPanel = document.getElementById('photoPanel');
    const lightbox  = document.getElementById('lightbox');
    const lightboxImg = document.getElementById('lightboxImg');
    const lightboxCaption = document.getElementById('lightboxCaption');

    // ============================================
    //  تایپ لوپ — فقط یک جمله
    // ============================================
    const TEXT = 'پاپا مریض نشو 💛';
    const typeEl = document.getElementById('typeText');
    let charIndex = 0;
    let isDeleting = false;

    const TYPE_SPEED   = 150;   // سرعت تایپ
    const DELETE_SPEED = 80;    // سرعت پاک کردن
    const PAUSE_END    = 2000;  // مکث بعد از کامل شدن
    const PAUSE_START  = 600;   // مکث قبل از تایپ دوباره

    function typeLoop() {
        if (!isDeleting) {
            typeEl.textContent = TEXT.substring(0, charIndex + 1);
            charIndex++;
            if (charIndex === TEXT.length) {
                isDeleting = true;
                setTimeout(typeLoop, PAUSE_END);
                return;
            }
            setTimeout(typeLoop, TYPE_SPEED);
        } else {
            typeEl.textContent = TEXT.substring(0, charIndex - 1);
            charIndex--;
            if (charIndex === 0) {
                isDeleting = false;
                setTimeout(typeLoop, PAUSE_START);
                return;
            }
            setTimeout(typeLoop, DELETE_SPEED);
        }
    }
    typeLoop();

    // ویدیو همیشه بی‌صدا
    function silenceVideo() {
        video.muted = true;
        video.volume = 0;
        video.defaultMuted = true;
    }
    silenceVideo();
    ['play','playing','loadedmetadata','canplay'].forEach(ev =>
        video.addEventListener(ev, silenceVideo));
    setInterval(silenceVideo, 500);

    // آهنگ
    music.volume = 1.0;
    function tryPlay() {
        video.play().catch(() => {});
        music.play().then(() => { btn.style.display = 'none'; })
                     .catch(() => { btn.style.display = 'block'; });
    }
    window.addEventListener('load', tryPlay);

    ['click','touchstart','keydown','mousemove','scroll'].forEach(ev => {
        document.addEventListener(ev, () => {
            if (music.paused) {
                music.play().then(() => { btn.style.display = 'none'; }).catch(() => {});
            }
        }, { passive: true });
    });
    btn.addEventListener('click', () => {
        music.play().then(() => { btn.style.display = 'none'; }).catch(() => {});
    });

    // منوی عکس‌ها
    menuBtn.addEventListener('click', (e) => {
        e.stopPropagation();
        photoPanel.classList.toggle('open');
    });
    document.addEventListener('click', (e) => {
        if (!photoPanel.contains(e.target) && e.target !== menuBtn) {
            photoPanel.classList.remove('open');
        }
    });

    document.querySelectorAll('.photo-item').forEach(item => {
        item.addEventListener('click', (e) => {
            e.stopPropagation();
            if (item.classList.contains('missing')) return;
            const name = item.dataset.photo;
            lightboxImg.src = '/media/photo?name=' + encodeURIComponent(name);
            lightboxCaption.textContent = name.replace('پاپا', 'پاپا ');
            lightbox.classList.add('open');
        });
    });

    function closeLightbox() { lightbox.classList.remove('open'); }
    lightbox.addEventListener('click', (e) => { if (e.target === lightbox) closeLightbox(); });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape') closeLightbox(); });
</script>

</body>
</html>
"""


# ============================================================
#  پیدا کردن فایل‌های مدیا
# ============================================================
AUDIO_EXTS = ('.mp3', '.m4a', '.aac', '.wav', '.ogg', '.opus', '.flac')
VIDEO_EXTS = ('.mp4', '.webm', '.mkv', '.mov')
IMAGE_EXTS = ('.jpg', '.jpeg', '.png', '.gif', '.webp', '.bmp')


def find_file(name, exts):
    if not os.path.exists(BASE_DIR):
        return None
    for f in os.listdir(BASE_DIR):
        if f.lower().endswith(exts) and name in f:
            return f
    return None


VIDEO_FILE = None
for f in os.listdir(BASE_DIR):
    if f.lower().endswith(VIDEO_EXTS) and 'پاپا' in f:
        VIDEO_FILE = f; break
if not VIDEO_FILE:
    for f in os.listdir(BASE_DIR):
        if f.lower().endswith(VIDEO_EXTS):
            VIDEO_FILE = f; break

AUDIO_FILE = find_file('پاپا1', AUDIO_EXTS)
if not AUDIO_FILE:
    for f in os.listdir(BASE_DIR):
        if f.lower().endswith(AUDIO_EXTS):
            AUDIO_FILE = f; break

PHOTOS = {}
for name in ['پاپا2', 'پاپا3', 'پاپا4']:
    found = find_file(name, IMAGE_EXTS)
    if found:
        PHOTOS[name] = found
        print(f"🖼️  {name} → {found}")
    else:
        print(f"⚠️  {name} (عکس) پیدا نشد")

print(f"🎵 آهنگ: {AUDIO_FILE}")
print(f"🎬 ویدیو: {VIDEO_FILE}")
print("=" * 60)


@app.route('/')
def index():
    return render_template_string(HTML)


@app.route('/media/audio')
def media_audio():
    if not AUDIO_FILE: abort(404)
    ext = AUDIO_FILE.lower().rsplit('.', 1)[-1]
    mime = {'mp3':'audio/mpeg', 'm4a':'audio/mp4', 'aac':'audio/aac',
            'wav':'audio/wav', 'ogg':'audio/ogg', 'opus':'audio/opus',
            'flac':'audio/flac'}.get(ext, 'audio/mpeg')
    return send_from_directory(BASE_DIR, AUDIO_FILE, conditional=True, mimetype=mime)


@app.route('/media/video')
def media_video():
    if not VIDEO_FILE: abort(404)
    return send_from_directory(BASE_DIR, VIDEO_FILE, conditional=True, mimetype='video/mp4')


@app.route('/media/photo')
def media_photo():
    from flask import request
    name = request.args.get('name', '')
    filename = PHOTOS.get(name)
    if not filename: abort(404)
    ext = filename.lower().rsplit('.', 1)[-1]
    mime = {'jpg':'image/jpeg', 'jpeg':'image/jpeg', 'png':'image/png',
            'gif':'image/gif', 'webp':'image/webp', 'bmp':'image/bmp'}.get(ext, 'image/jpeg')
    return send_from_directory(BASE_DIR, filename, mimetype=mime)


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)