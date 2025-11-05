from flask import Flask, render_template, request
import google.generativeai as genai

# --- إعدادات الذكاء الاصطناعي ---
# استبدل 'YOUR_API_KEY' بمفتاحك الحقيقي
API_KEY = 'AIzaSyA91usFApUzzJ1Y1LTSgw36NxXUecOD0UQ' 
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

# --- إنشاء تطبيق فلاسك ---
app = Flask(__name__)

# --- تعريف المسار الرئيسي للتطبيق ---
# سيستقبل هذا المسار الآن طلبات GET و POST
@app.route('/', methods=['GET', 'POST'])
def home():
    # إذا كان الطلب من نوع POST (المستخدم ضغط على زر التلخيص)
    if request.method == 'POST':
        # 1. احصل على النص من النموذج في ملف HTML
        # 'news_text' هو اسم حقل الـ <textarea>
        article_text = request.form['news_text']
        
        # تحقق من أن النص ليس فارغًا
        if not article_text.strip():
            # إذا كان فارغًا، أعد عرض الصفحة الرئيسية مع رسالة خطأ (يمكن تطويرها لاحقًا)
            return render_template('index.html', summary="", article="")

        # 2. إنشاء الطلب (Prompt) للنموذج
        prompt = f"لخص المقال الإخباري التالي في 5 نقاط رئيسية وواضحة باللغة العربية:\n\n{article_text}"
        
        # 3. استدعاء النموذج للحصول على الملخص
        response = model.generate_content(prompt)
        summary_text = response.text
        
        # 4. إرسال البيانات (الملخص والنص الأصلي) إلى ملف الـ HTML لعرضها
        return render_template('index.html', 
                               summary=summary_text, 
                               article=article_text)
    
    # إذا كان الطلب من نوع GET (المستخدم فتح الصفحة لأول مرة)
    # فقط اعرض الصفحة مع متغيرات فارغة
    return render_template('index.html', summary="", article="")

# --- تشغيل الخادم ---
if __name__ == '__main__':
    app.run(debug=True)
