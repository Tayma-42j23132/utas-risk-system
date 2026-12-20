import os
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

# مسارات ملفات الأصول (الشعار والخريطة والبيانات)
BASE = os.path.dirname(os.path.abspath(__file__))
LOGO_PATH = os.path.join(BASE, "assets", "utas_logo.png")
MAP_PATH = os.path.join(BASE, "assets", "campus_map.png")
DATA_PATH = os.path.join(BASE, "data", "data.csv")

# ============================================
# 🌐 تهيئة اللغة (الإنجليزية افتراضية)
# ============================================
if "lang" not in st.session_state:
    st.session_state.lang = "en"
if "logged" not in st.session_state:
    st.session_state.logged = False

# قراءة اللغة من الرابط (?lang=en أو ?lang=ar)
params = st.query_params
if params.get("lang") in ("en", "ar"):
    st.session_state.lang = params["lang"]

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
    "demo": {"en": "💡 Demo: admin/admin123 · user1/user123 · elec|hse|maint|equip/resp123",
             "ar": "💡 للتجربة: admin/admin123 · user1/user123 · elec|hse|maint|equip/resp123"},
    "welcome": {"en": "Welcome", "ar": "مرحباً"},
    "report": {"en": "⚠️ Report a Risk", "ar": "⚠️ إبلاغ عن خطر"},
    "my_reports": {"en": "📋 My Reports", "ar": "📋 تقاريري"},
    "reports": {"en": "📋 Reports", "ar": "📋 التقارير"},
    "assigned": {"en": "📥 Assigned Reports", "ar": "📥 التقارير المُسندة"},
    "history": {"en": "📜 History", "ar": "📜 السجل"},
    "users": {"en": "👥 Users", "ar": "👥 المستخدمون"},
    "settings": {"en": "⚙️ Settings", "ar": "⚙️ الإعدادات"},
    "track": {"en": "🔍 Track", "ar": "🔍 تتبع"},
    "logout": {"en": "🚪 Logout", "ar": "🚪 خروج"},
    "total": {"en": "Total Reports", "ar": "إجمالي التقارير"},
    "new": {"en": "New", "ar": "جديد"},
    "progress": {"en": "In Progress", "ar": "قيد المعالجة"},
    "resolved": {"en": "Resolved", "ar": "تم الحل"},
    "risk_title": {"en": "Risk Title", "ar": "عنوان الخطر"},
    "risk_type": {"en": "Risk Type", "ar": "نوع الخطر"},
    "ai_suggest": {"en": "Not sure - let the AI suggest", "ar": "غير متأكد - دع الذكاء يقترح"},
    "location": {"en": "Location / Department", "ar": "الموقع / القسم"},
    "date": {"en": "Date and Time", "ar": "التاريخ والوقت"},
    "description": {"en": "Risk Description", "ar": "وصف الخطر"},
    "privacy": {"en": "Do not write names or personal identifiers in the description.",
                "ar": "لا تكتب أسماء أو بيانات شخصية في الوصف."},
    "attach": {"en": "Attach Image (Optional)", "ar": "إرفاق صورة (اختياري)"},
    "more_details": {"en": "Additional details (helps the AI)", "ar": "تفاصيل إضافية (تساعد الذكاء)"},
    "submit": {"en": "✅ Submit Report", "ar": "✅ إرسال التقرير"},
    "cancel": {"en": "❌ Cancel", "ar": "❌ إلغاء"},
    "success": {"en": "✅ Report submitted! Tracking code:", "ar": "✅ تم الإرسال! كود التتبع:"},
    "emergency": {"en": "If there is an immediate danger to life (fire, gas leak, electric shock), call the emergency number / campus security FIRST. This form is not an emergency line.",
                  "ar": "إذا كان هناك خطر فوري على الحياة (حريق، تسرب غاز، صدمة كهربائية)، اتصل بالطوارئ/أمن الجامعة أولاً. هذا النموذج ليس خط طوارئ."},
    "demo_banner": {"en": "DEMO DATA: all reports and accounts shown are sample data, not real incidents.",
                    "ar": "بيانات تجريبية: جميع التقارير والحسابات المعروضة بيانات عينة وليست حوادث حقيقية."},
    "map_title": {"en": "📍 Location on campus (optional)", "ar": "📍 الموقع في الحرم (اختياري)"},
    "map_help": {"en": "Click a numbered building on the map, or choose it from the list. You can skip this.",
                 "ar": "اضغط على مبنى مرقّم في الخريطة، أو اختره من القائمة. يمكنك تجاوز هذه الخطوة."},
    "choose_list": {"en": "Or choose from the list", "ar": "أو اختر من القائمة"},
    "tab_new": {"en": "🆕 New", "ar": "🆕 جديد"},
    "tab_prog": {"en": "⏳ In Progress", "ar": "⏳ قيد المعالجة"},
    "tab_done": {"en": "✅ Done", "ar": "✅ مكتمل"},
    "no_reports": {"en": "No reports match.", "ar": "لا توجد تقارير مطابقة."},
    "assigned_title": {"en": "Assigned Report", "ar": "التقرير المُسند"},
    "your_response": {"en": "✍️ Your Response", "ar": "✍️ ردك"},
    "solution": {"en": "Solution / Actions Taken", "ar": "الحل / الإجراءات المتخذة"},
    "status": {"en": "Status", "ar": "الحالة"},
    "exp_date": {"en": "Expected Completion Date", "ar": "تاريخ الانتهاء المتوقع"},
    "evidence": {"en": "Attach Evidence (Optional)", "ar": "إرفاق دليل (اختياري)"},
    "send_admin": {"en": "📤 Send to Admin", "ar": "📤 إرسال للإدارة"},
    "sent_ok": {"en": "✅ Sent to administrator!", "ar": "✅ تم إرسال الرد للإدارة!"},
    "add_user": {"en": "➕ Add User", "ar": "➕ إضافة مستخدم"},
    "del_user": {"en": "Delete selected user", "ar": "حذف المستخدم المحدد"},
    "create": {"en": "Create", "ar": "إنشاء"},
    "full_name": {"en": "Full name", "ar": "الاسم الكامل"},
    "uname": {"en": "Username", "ar": "اسم المستخدم"},
    "resp_dept": {"en": "Responsible Department", "ar": "القسم المسؤول"},
    "ai_model": {"en": "AI model & training data", "ar": "نموذج الذكاء الاصطناعي وبيانات التدريب"},
    "ai_note": {"en": "Only human-verified, real reports should be used for training. Demo rows are excluded by default.",
                "ar": "يجب استخدام التقارير الحقيقية المُحققة فقط للتدريب. صفوف الديمو مستثناة افتراضياً."},
    "synth_warn": {"en": "Trained on SYNTHETIC sample data, not real incidents. Do not quote scores as real accuracy.",
                   "ar": "تم التدريب على بيانات تجريبية وليست حوادث حقيقية. لا تعتبر النتائج دقة حقيقية."},
    "download": {"en": "Download Excel", "ar": "تنزيل Excel"},
    "train_verified": {"en": "Train model on verified data", "ar": "تدريب النموذج على بيانات محققة"},
    "train_syn": {"en": "Re-train on synthetic dataset", "ar": "إعادة التدريب على البيانات التجريبية"},
    "track_title": {"en": "🔍 Track a report", "ar": "🔍 تتبع تقرير"},
    "track_code": {"en": "Tracking code", "ar": "كود التتبع"},
    "not_found": {"en": "Report not found.", "ar": "التقرير غير موجود."},
}

def t(key):
    """ترجمة النص حسب اللغة"""
    return T.get(key, {}).get(st.session_state.lang, key)

def v(text):
    """ترجمة قيم الحالات وأنواع المخاطر داخل الجداول"""
    M = {"New": "جديد", "Sent to Responsible": "أُرسل للمسؤول", "In Progress": "قيد المعالجة",
         "Done": "مكتمل", "Closed": "مغلق", "Returned": "مُعاد",
         "Chemical Hazard": "خطر كيميائي", "Fire Hazard": "خطر حريق",
         "Electrical Hazard": "خطر كهربائي", "Equipment Damage": "تلف معدات",
         "Poor Housekeeping": "سوء نظافة", "Physical Hazard": "خطر فيزيائي",
         "Visitor": "زائر"}
    return M.get(text, text) if st.session_state.lang == "ar" else text

# ============================================
# 📊 تحميل البيانات من data.csv
# ============================================
@st.cache_data
def load_reports():
    if os.path.exists(DATA_PATH):
        return pd.read_csv(DATA_PATH)
    # بيانات احتياطية (نفس محتوى data.csv) إذا لم يوجد الملف
    return pd.DataFrame({
        "ID": ["RPT-DEMO-001", "RPT-DEMO-003", "RPT-DEMO-018"],
        "Title": ["Exposed wires near projector", "Chemical spill on bench", "أسلاك مكشوفة خلف السبورة"],
        "Risk Type": ["Electrical Hazard", "Chemical Hazard", "Electrical Hazard"],
        "Location": ["IT Building", "Admin & Finance", "IT Building"],
        "Reported By": ["Visitor", "Visitor", "Visitor"],
        "Date": ["10 Dec 2026", "14 Nov 2026", "12 Dec 2026"],
        "Status": ["New", "Sent to Responsible", "Sent to Responsible"],
    })

# ============================================
# 🗺️ توزيع أنواع المخاطر على الجهات المسؤولة
# ============================================
DEPT_RISKS = {
    "elec":  ["Electrical Hazard"],
    "hse":   ["Chemical Hazard", "Fire Hazard"],
    "maint": ["Poor Housekeeping", "Physical Hazard"],
    "equip": ["Equipment Damage"],
}

# قائمة م
