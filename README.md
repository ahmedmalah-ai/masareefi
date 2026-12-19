# مصاريفي — النشر على Render

الحساب: ahmedmalah.ai@gmail.com (الإيميل الموحد)، خطة Free، من غير كارت.

1. اعمل repo جديد على GitHub ahmedmalah-ai باسم `masareefi` وارفع ملفات الفولدر ده كلها في الجذر: `app.py`, `Dockerfile`, `render.yaml`, `index.html`, `manifest.webmanifest`, `masareefi-180.png`, `masareefi-192.png`, `masareefi-512.png`.
2. في Render: New ← Web Service ← Public Git Repository وحط لينك الـ repo، الاسم `masareefi`، Docker، الخطة Free (اتأكد إنها $0 مش المدفوعة).
3. بعد النشر افتح لينك الخدمة وتأكد إن «مصاريفي» بتفتح باللوجو، و`/health` بيرد ok.
4. حدّث رابط الربط في اختصار الآيفون للينك الجديد + `?t=`، وامسح أيقونة الشاشة الرئيسية القديمة وضيفها من جديد عشان اللوجو والاسم يتحدثوا.

ملحوظة: البيانات محفوظة على جهاز أحمد (localStorage)، فالانتقال للينك الجديد يعني استيراد ملف `masareefi-import.json` من جديد مرة واحدة. Render Free بينام بعد 15 دقيقة خمول وأول فتح بعده بياخد حوالي دقيقة.
