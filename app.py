from flask import Flask, request, send_file
from flask_cors import CORS
import yt_dlp
import os

app = Flask(__name__)
CORS(app) # Разрешает запросы с вашего сайта

@app.route('/download')
def download():
    video_url = request.args.get('url')
    
    # Настройки для скачивания (TikTok без водяных знаков подхватывается автоматически)
    ydl_opts = {
        'format': 'best',
        'outtmpl': 'video.%(ext)s',
        'noplaylist': True,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(video_url, download=True)
            filename = ydl.prepare_filename(info)
            
            return send_file(filename, as_attachment=True)
    except Exception as e:
        return str(e), 500

if __name__ == '__main__':
    app.run(port=5000)
