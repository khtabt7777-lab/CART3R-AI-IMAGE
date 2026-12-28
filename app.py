import os
import base64
from pathlib import Path
import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="CART3R AI IMAGE", page_icon="🎨", layout="centered")

st.markdown("""
<style>
.stApp {background: #101014; color: #f5f5f5;}
h1, h2, h3 {color: #ff4545;}
div.stButton > button {background:#d92727;color:white;border:0;border-radius:10px;}
</style>
""", unsafe_allow_html=True)

st.title("🎨 CART3R AI IMAGE")
st.caption("حوّل وصفك إلى صورة باستخدام الذكاء الاصطناعي")

with st.sidebar:
    st.header("الإعدادات")
    model = st.selectbox("نموذج الصور", ["gpt-image-1"])
    size_label = st.selectbox("حجم الصورة", ["1024 × 1024", "1536 × 1024", "1024 × 1536"])
    quality = st.selectbox("الجودة", ["medium", "high", "low"], index=0)
    st.caption("يتطلب مفتاح OpenAI API. استخدام API قد يترتب عليه رسوم منفصلة.")

size_map = {
    "1024 × 1024": "1024x1024",
    "1536 × 1024": "1536x1024",
    "1024 × 1536": "1024x1536",
}

api_key = os.getenv("OPENAI_API_KEY", "")
try:
    if not api_key and "OPENAI_API_KEY" in st.secrets:
        api_key = st.secrets["OPENAI_API_KEY"]
except Exception:
    pass

prompt = st.text_area("اكتب وصف الصورة", placeholder="مثال: مدينة مستقبلية وقت الغروب، أضواء نيون، تفاصيل سينمائية...", height=130)
style = st.selectbox("النمط الفني", ["واقعي", "سينمائي", "أنمي", "ثلاثي الأبعاد", "لوحة زيتية", "خيال علمي", "مائي"])
generate = st.button("إنشاء الصورة", use_container_width=True)

if generate:
    if not prompt.strip():
        st.warning("اكتب وصف الصورة أولاً.")
    elif not api_key:
        st.error("أضف مفتاح OPENAI_API_KEY في Secrets على Streamlit أو كمتغير بيئة. لا تضع المفتاح داخل ملفات المشروع.")
    else:
        full_prompt = f"{prompt.strip()}. Artistic style: {style}."
        try:
            with st.spinner("جارٍ إنشاء الصورة..."):
                client = OpenAI(api_key=api_key)
                result = client.images.generate(
                    model=model,
                    prompt=full_prompt,
                    size=size_map[size_label],
                    quality=quality,
                )
                image_bytes = base64.b64decode(result.data[0].b64_json)
            out_dir = Path("outputs")
            out_dir.mkdir(exist_ok=True)
            out_path = out_dir / "cart3r_generated.png"
            out_path.write_bytes(image_bytes)
            st.success("تم إنشاء الصورة!")
            st.image(image_bytes, caption="CART3R AI IMAGE", use_container_width=True)
            st.download_button("تنزيل الصورة PNG", data=image_bytes, file_name="CART3R_image.png", mime="image/png", use_container_width=True)
        except Exception as e:
            st.error(f"تعذر إنشاء الصورة: {e}")

st.divider()
st.caption("CART3R AI IMAGE • مشروع تجريبي مفتوح المصدر. يجب الالتزام بسياسات الاستخدام والقوانين.")
