import os
from django.conf import settings

# Create your views here.
import yt_dlp
from django.shortcuts import render
from django.http import HttpResponse
from .models import DownloadStats  # 1. استيراد الموديل
def download_reels(request):
    if request.method == 'POST':
        video_url = request.POST.get('url', '').strip()
        
        # التحقق من أن الرابط يخص انستجرام
        if 'instagram.com' not in video_url:
            return render(request, 'index.html', {'error': 'عذراً، يرجى إدخال رابط إنستجرام صحيح'})
        cookie_path = os.path.join(settings.BASE_DIR, 'cookies.txt')
        
        # إعدادات yt-dlp
        ydl_opts = {
            'format': 'best', # اختيار أفضل جودة متوفرة
            'quiet': True,
            'no_warnings': True,
            'cookiefile': cookie_path,
            'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36',
        }

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                # استخراج معلومات الفيديو دون تحميله فعلياً على السيرفر
                info = ydl.extract_info(video_url, download=False)
                video_direct_url = info.get('url')
                video_title = info.get('title', 'instagram_reel')

                stats, created = DownloadStats.objects.get_or_create(id=1)
                stats.total_downloads += 1
                stats.save()

                # خيار (أ): إرسال رابط الفيديو المباشر للمستخدم ليحمله
                return render(request, 'download.html', {
                    'video_url': video_direct_url,
                    'title': video_title
                })

        except Exception as e:
            return HttpResponse(f"حدث خطأ: {str(e)}")

    return render(request, 'index.html')