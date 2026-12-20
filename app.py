import streamlit as st
import pandas as pd
from datetime import date

# ============================================
# 🎨 إعدادات الصفحة
# ============================================
st.set_page_config(page_title="UTAS Risk Management", page_icon="🛡️", layout="wide")

# ألوان الهوية البصرية لجامعة UTAS
NAVY = "#13317f"      # كحلي (اللون الرئيسي)
ORANGE = "#f47b20"    # برتقالي (اللون الثانوي)
BG = "#f3f6fb"        # خلفية فاتحة

# ============================================
# 🌐 تهيئة اللغة (الإنجليزية افتراضية)
# ============================================
if "lang" not in st.session_state:
    st.session_state.lang = "en"
if "logged" not in st.session_state:
    st.session_state.logged = False

# ============================================
# 📚 قاموس الترجمة (بسيط)
# ============================================
T = {
    "sys_name": {"en": "UTAS Risk Management System", "ar": "نظام إدارة المخاطر"},
    "org": {"en": "University of Technology and Applied Sciences - Salalah", "ar": "جامعة العلوم التطبيقية والتقنية - صلالة"},
    "login": {"en": "🔐 Login", "ar": "🔐 تسجيل الدخول"},
    "username": {"en": "Username or Email", "ar": "اسم المستخدم أو البريد"},
    "password": {"en": "Password", "ar": "كلمة المرور"},
    "role": {"en": "Role", "ar": "الصلاحية"},
    "login_btn": {"en": "Login", "ar": "دخول"},
    "demo": {"en": "💡 Demo: admin / admin123", "ar": "💡 للتجربة: admin / admin123"},
    "welcome": {"en": "Welcome", "ar": "مرحباً"},
    "dashboard": {"en": "📊 Dashboard", "ar": "📊 لوحة التحكم"},
    "report": {"en": "⚠️ Report a Risk", "ar": "⚠️ إبلاغ عن خطر"},
    "my_reports": {"en": "📋 My Reports", "ar": "📋 تقاريري"},
    "assigned": {"en": "📥 Assigned Reports", "ar": "📥 التقارير المُسندة"},
    "users": {"en": "👥 Users", "ar": "👥 المستخدمون"},
    "history": {"en": "📜 History", "ar": "📜 السجل"},
    "settings": {"en": "⚙️ Settings", "ar": "⚙️ الإعدادات"},
    "logout": {"en": "🚪 Logout", "ar": "🚪 خروج"},
    "total": {"en": "Total Reports", "ar": "إجمالي التقارير"},
    "new": {"en": "New", "ar": "جديد"},
    "progress": {"en": "In Progress", "ar": "قيد المعالجة"},
    "resolved": {"en": "Resolved", "ar": "تم الحل"},
    "risk_title": {"en": "Risk Title", "ar": "عنوان الخطر"},
    "risk_type": {"en": "Risk Type", "ar": "نوع الخطر"},
    "location": {"en": "Location / Department", "ar": "الموقع / القسم"},
    "date": {"en": "Date", "ar": "التاريخ"},
    "description": {"en": "Description", "ar": "الوصف"},
    "submit": {"en": "✅ Submit Report", "ar": "✅ إرسال التقرير"},
    "cancel": {"en": "❌ Cancel", "ar": "❌ إلغاء"},
    "success": {"en": "✅ Report submitted!", "ar": "✅ تم الإرسال!"},
    "switch_lang": {"en": "العربية", "ar": "English"},
}

def t(key):
    """ترجمة النص حسب اللغة"""
    return T.get(key, {}).get(st.session_state.lang, key)

def switch_lang():
    """تبديل اللغة"""
    st.session_state.lang = "ar" if st.session_state.lang == "en" else "en"
    st.rerun()

# ============================================
# 💄 تنسيقات CSS (بسيطة)
# ============================================
def get_css():
    rtl = "rtl" if st.session_state.lang == "ar" else "ltr"
    return f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;700&display=swap');
    * {{ font-family: 'Cairo', sans-serif; }}
    html, body, [data-testid="stAppViewContainer"] {{ direction: {rtl}; }}
    [data-testid="stAppViewContainer"] {{ background: {BG}; }}
    
    .header {{
        background: {NAVY}; color: white; padding: 20px 30px;
        border-radius: 12px; margin-bottom: 20px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }}
    .header h1 {{ color: white; margin: 0; }}
    
    .card {{
        background: white; padding: 20px; border-radius: 12px
