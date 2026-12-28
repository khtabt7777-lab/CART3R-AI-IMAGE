# CART3R AI IMAGE

تطبيق ويب بسيط باللغة العربية لإنشاء الصور من الوصف النصي باستخدام OpenAI Images API.

## التشغيل على الكمبيوتر

1. ثبّت Python 3.10 أو أحدث.
2. افتح مجلد المشروع وثبّت المتطلبات:

   ```bash
   pip install -r requirements.txt
   ```

3. عيّن متغير البيئة `OPENAI_API_KEY` بمفتاح API الخاص بك.
4. شغّل التطبيق:

   ```bash
   streamlit run app.py
   ```

## النشر على Streamlit Community Cloud

1. ارفع ملفات المشروع إلى مستودع GitHub.
2. أنشئ تطبيقاً جديداً في Streamlit Community Cloud.
3. اختر المستودع والفرع `main` والملف `app.py`.
4. في إعدادات Secrets أضف:

   ```toml
   OPENAI_API_KEY = "ضع_مفتاح_API_الخاص_بك"
   ```

5. انشر التطبيق.

**مهم:** لا ترفع مفتاح API إلى GitHub ولا ترسله في المحادثات. استخدام OpenAI API قد يتطلب إعداد فوترة، وهو منفصل عن اشتراك ChatGPT.
