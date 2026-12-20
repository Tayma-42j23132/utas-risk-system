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
    "forgot": {"en": "Forgot password?", "ar": "نسيت كلمة المرور؟"},
    "visitor_btn": {"en": "Report a risk without logging in (visitor)", "ar": "الإبلاغ عن خطر دون تسجيل (زائر)"},
    "demo": {"en": "💡 Demo: admin/admin123 · user1/user123 · elec|hse|maint|equip/resp123",
             "ar": "💡 للتجربة: admin/admin123 · user1/user123 · elec|hse|maint|equip/resp123"},
    "welcome": {"en": "Welcome", "ar": "مرحباً"},
    "report": {"en": "⚠️ Report a Risk", "ar": "⚠️ إبلاغ عن خطر"},
    "my_reports": {"en": "📋 My Reports", "ar": "📋 تقاريري"},
    "reports": {"en": "📋 Reports", "ar": "📋 التقارير"},
    "assigned": {"en": "📥 Assigned Reports", "ar": "📥 التقارير المُسندة"},
    "history": {"en": "📜 History", "ar": "📜 السجل"},
    "track": {"en": "🔍 Track", "ar": "🔍 تتبع"},
    "users": {"en": "👥 Users", "ar": "👥 المستخدمون"},
    "settings": {"en": "⚙️ Settings", "ar": "⚙️ الإعدادات"},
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
    "privacy": {"en": "Do not write names or personal identifiers in the description.", "ar": "لا تكتب أسماء أو بيانات شخصية في الوصف."},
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
    "showing": {"en": "Showing", "ar": "عرض"},
    "reports_word": {"en": "reports", "ar": "تقارير"},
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
# 💄 تنسيقات CSS (نفس تصميمك + RTL/LTR)
# ============================================
def get_css():
    rtl = "rtl" if st.session_state.lang == "ar" else "ltr"
    align = "right" if rtl == "rtl" else "left"
    return f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;700&display=swap');
    * {{ font-family: 'Cairo', sans-serif; }}
    html, body, [data-testid="stAppViewContainer"], [data-testid="stSidebar"] {{ direction: {rtl}; text-align: {align}; }}
    [data-testid="stAppViewContainer"] {{ background: {BG}; }}
    header[data-testid="stHeader"] {{ display: none; }}

    .header {{
        background: {NAVY}; color: white; padding: 20px 30px;
        border-radius: 12px; margin-bottom: 20px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }}
    .header h1 {{ color: white; margin: 0; }}

    .card {{
        background: white; padding: 20px; border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        border-bottom: 4px solid {ORANGE};
        text-align: center;
    }}
    .card h3 {{ color: #666; font-size: 0.9rem; margin: 0; }}
    .card h1 {{ color: {NAVY}; font-size: 2.5rem; margin: 10px 0 0; }}

    .stButton > button {{
        background: {ORANGE}; color: white; border: none;
        border-radius: 8px; font-weight: 600;
    }}

    .chip {{
        display: inline-block; padding: 4px 14px;
        border-radius: 20px; font-weight: 600; font-size: 0.82rem;
        color: white;
    }}

    /* روابط اللغة EN / ع في الشريط العلوي */
    .lang-link {{
        color: white; text-decoration: none; font-weight: 700;
        font-size: 1rem; margin: 0 8px; padding: 5px 14px;
        border-radius: 6px;
    }}
    .lang-link.active {{ background: {ORANGE}; }}

    /* تنبيه الطوارئ */
    .alert {{
        border-{"right" if rtl == "rtl" else "left"}: 5px solid #c62828;
        background: #fdecea; padding: 12px 16px; border-radius: 8px;
        color: #611a15; margin-bottom: 16px;
    }}
    /* بانر الديمو */
    .demo {{
        background: #fff4e5; border: 1px solid #ffb74d; padding: 8px 14px;
        border-radius: 8px; font-size: 0.85rem; color: #5d4037; margin-top: 16px;
    }}
    /* حقول تفاصيل التقرير */
    .field-label {{ font-weight: 700; font-size: 0.85rem; margin-top: 0.5rem; color: #222; }}
    .field-val {{ font-size: 0.92rem; color: #333; margin-bottom: 0.3rem; }}

    h1, h2, h3 {{ color: {NAVY}; }}
</style>
"""

st.markdown(get_css(), unsafe_allow_html=True)

# شارات الحالة بالألوان
CHIP = {"New": ("#e3f0ff", "#1a5fb4"), "Sent to Responsible": ("#dbe9ff", "#13317f"),
        "In Progress": ("#ffe9d6", "#c25e00"), "Done": ("#dff5e3", "#1e7a34"),
        "Closed": ("#e6e8ec", "#444"), "Returned": ("#fde2e1", "#b3261e")}

def chip(status):
    bg, fg = CHIP.get(status, ("#eee", "#333"))
    return f'<span class="chip" style="background:{bg};color:{fg}">{v(status)}</span>'

# ============================================
# 📊 تحميل البيانات من data.csv
# ============================================
@st.cache_data
def load_reports():
    if os.path.exists(DATA_PATH):
        return pd.read_csv(DATA_PATH)
    # بيانات احتياطية مطابقة لمحتوى data.csv
    return pd.DataFrame({
        "ID": ["RPT-DEMO-015", "RPT-DEMO-004", "RPT-DEMO-018", "RPT-DEMO-016", "RPT-DEMO-001",
               "RPT-DEMO-007", "RPT-DEMO-008", "RPT-DEMO-017", "RPT-DEMO-014", "RPT-DEMO-013",
               "RPT-DEMO-009", "RPT-DEMO-002", "RPT-DEMO-005", "RPT-DEMO-003", "RPT-DEMO-011",
               "RPT-DEMO-010", "RPT-DEMO-020", "RPT-DEMO-019", "RPT-DEMO-012", "RPT-DEMO-006"],
        "Title": ["Strong fumes in the lab", "Fire extinguisher is missing next to the workshop door",
                  "أسلاك مكشوفة خلف السبورة في القاعة", "Storage room is messy and materials stacked unsafe",
                  "Exposed wires hanging from the ceiling near the projector", "Lathe machine broke down",
                  "Emergency exit blocked by stacked boxes", "انسكاب مادة كيميائية في المختبر وبدون ملصق على القارورة",
                  "Smoke detector not working in the library hall", "Broken tile on the walkway",
                  "Poor lighting in the stairs", "Wet floor in the corridor after the AC leak",
                  "Cables on the floor behind the instructor desk", "Chemical spill on the bench in the lab",
                  "Gas smell near the lab storage room", "Overloaded socket with many extension plugs in the office",
                  "المكيف لا يعمل والحرارة عالية جدا في المعمل", "الأرضية مبللة في الممر والناس ينزلقون",
                  "Rust and corrosion on the old equipment frame", "Waste bin is overflowing and not emptied for days"],
        "Risk Type": ["Chemical Hazard", "Fire Hazard", "Electrical Hazard", "Poor Housekeeping",
                      "Electrical Hazard", "Equipment Damage", "Fire Hazard", "Chemical Hazard",
                      "Fire Hazard", "Physical Hazard", "Physical Hazard", "Physical Hazard",
                      "Poor Housekeeping", "Chemical Hazard", "Fire Hazard", "Electrical Hazard",
                      "Physical Hazard", "Physical Hazard", "Equipment Damage", "Poor Housekeeping"],
        "Location": ["Business Studies Building (BUSS.)", "Civil & Architecture Engineering (CIVL)",
                     "Information Technology Building (I.T.)", "Administration & Finance (Bldg. #1)",
                     "Information Technology Building (I.T.)", "Career Guidance Building",
                     "Multi-Purpose Building", "Administration & Finance (Bldg. #1)",
                     "Mechanical Workshop", "Chemical & Petrochemical Eng. / Physics & Chemistry",
                     "Administration & Finance (Bldg. #1)", "Library (inside I.T. Building)",
                     "Multi-Purpose Building", "Administration & Finance (Bldg. #1)",
                     "Career Guidance Building", "Library (inside I.T. Building)",
                     "Library (inside I.T. Building)", "Electrical & Electronic Engineering (ELEC.)",
                     "Information Technology Building (I.T.)", "Administration & Finance (Bldg. #1)"],
        "Reported By": ["Visitor"] * 20,
        "Date": ["19 Dec 2026", "17 Dec 2026", "12 Dec 2026", "11 Dec 2026", "10 Dec 2026",
                 "01 Dec 2026", "28 Nov 2026", "25 Nov 2026", "23 Nov 2026", "19 Nov 2026",
                 "18 Nov 2026", "18 Nov 2026", "15 Nov 2026", "14 Nov 2026", "13 Nov 2026",
                 "12 Nov 2026", "11 Nov 2026", "11 Nov 2026", "11 Nov 2026", "11 Nov 2026"],
        "Status": ["Done", "New", "Sent to Responsible", "New", "New", "New", "Done", "Closed",
                   "In Progress", "New", "Done", "Closed", "Sent to Responsible", "Sent to Responsible",
                   "Done", "New", "Done", "New", "Closed", "Closed"],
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

# قائمة مباني الحرم (من الخريطة الرسمية)
BUILDINGS = [
    "Administration & Finance (Bldg. #1)", "Business Studies Building (BUSS.)",
    "Career Guidance Building", "Chemical & Petrochemical Eng. / Physics & Chemistry",
    "Civil & Architecture Engineering (CIVL)", "Electrical & Electronic Engineering (ELEC.)",
    "Information Technology Building (I.T.)", "Library (inside I.T. Building)",
    "Mechanical Workshop", "Multi-Purpose Building",
]

# ============================================
# 🌐 روابط اللغة (EN / ع) في الشريط العلوي
# ============================================
def lang_links():
    en_active = "active" if st.session_state.lang == "en" else ""
    ar_active = "active" if st.session_state.lang == "ar" else ""
    st.markdown(
        f'<a class="lang-link {en_active}" href="?lang=en" target="_top">EN</a>'
        f'<a class="lang-link {ar_active}" href="?lang=ar" target="_top">ع</a>',
        unsafe_allow_html=True,
    )

def demo_banner():
    st.markdown(f'<div class="demo">{t("demo_banner")}</div>', unsafe_allow_html=True)

# ============================================
# 🖼️ عرض الجدول مع ترجمة الأعمدة والقيم
# ============================================
def show_table(df):
    out = df.copy()
    if "Risk Type" in out.columns:
        out["Risk Type"] = out["Risk Type"].map(v)
    if "Reported By" in out.columns:
        out["Reported By"] = out["Reported By"].map(v)
    if "Status" in out.columns:
        out["Status"] = out["Status"].map(v)
    cols = {"ID": "ID", "Title": t("risk_title"), "Risk Type": t("risk_type"),
            "Location": t("location"), "Reported By": t("welcome"),
            "Date": t("date"), "Status": t("status")}
    out = out.rename(columns=cols)
    st.dataframe(out, use_container_width=True, hide_index=True)

# ============================================
# 🔐 صفحة تسجيل الدخول
# ============================================
if not st.session_state.logged:
    lang_col1, lang_col2 = st.columns([5, 1])
    with lang_col2:
        lang_links()

    st.markdown(f"""
    <div class="header">
        <h1>🛡️ {t('sys_name')}</h1>
        <p>{t('org')}</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([1, 1])

    with col1:
        with st.container(border=True):
            st.subheader(t('login'))
            user = st.text_input(t('username'))
            pwd = st.text_input(t('password'), type="password")
            role = st.selectbox(t('role'), ["User", "Administrator", "Responsible Person"])

            if st.button(t('login_btn'), use_container_width=True):
                DEMO = {"user1": ("user123", "User"), "admin": ("admin123", "Administrator"),
                        "elec": ("resp123", "Responsible Person"), "hse": ("resp123", "Responsible Person"),
                        "maint": ("resp123", "Responsible Person"), "equip": ("resp123", "Responsible Person")}
                if user in DEMO and DEMO[user][0] == pwd:
                    st.session_state.logged = True
                    st.session_state.user = user
                    st.session_state.role = DEMO[user][1]
                    st.session_state.name = {"user1": "Ahmed Al Balushi", "admin": "Demo Admin",
                                             "elec": "Demo Electrical Officer", "hse": "Demo HSE Officer",
                                             "maint": "Demo Maintenance Officer",
                                             "equip": "Demo Equipment Officer"}[user]
                    st.rerun()
                else:
                    st.error("⚠️ Please enter a valid demo account")

            st.caption(t('demo'))

    with col2:
        # 🏛️ شعار الجامعة من assets
        if os.path.exists(LOGO_PATH):
            st.image(LOGO_PATH, use_container_width=True)
        else:
            st.markdown(f"""
            <div class="card" style="padding: 40px;">
                <h2 style="color: {NAVY};">🏛️ University of Technology<br>and Applied Sciences</h2>
                <p style="color: #666; font-size: 1.1rem;">📍 Salalah - Oman</p>
            </div>
            """, unsafe_allow_html=True)
    st.stop()

# ============================================
# 🏠 الشريط العلوي (بعد الدخول)
# ============================================
lang_col1, lang_col2 = st.columns([4, 1])
with lang_col2:
    lang_links()

st.markdown(f"""
<div class="header">
    <div style="display: flex; justify-content: space-between; align-items: center;">
        <div>
            <h1 style="font-size: 1.5rem;">🛡️ UTAS RMS</h1>
            <p style="margin: 0;">{t('welcome')}, {st.session_state.get('name', st.session_state.user)} 👋</p>
        </div>
        <div style="font-size: 1.5rem;">🔔</div>
    </div>
</div>
""", unsafe_allow_html=True)

# ============================================
# ⭐ نظام الأدوار - كل دور يرى صفحاته فقط
# ============================================
role = st.session_state.get("role", "User")

if role == "Administrator":
    pages_list = [t('reports'), t('users'), t('settings')]
elif role == "Responsible Person":
    pages_list = [t('assigned'), t('history')]
else:  # User
    pages_list = [t('report'), t('my_reports')]

# ============================================
# 📚 الشريط الجانبي
# ============================================
with st.sidebar:
    st.markdown(f"### 🛡️ UTAS System")
    st.markdown(f"**{t('role')}:** {role}")
    st.markdown("---")
    page = st.radio("Menu", pages_list, label_visibility="collapsed")
    st.markdown("---")
    if st.button(t('logout'), use_container_width=True):
        st.session_state.logged = False
        st.rerun()

# ============================================
# ⚠️ إبلاغ عن خطر (User) - مع الخريطة
# ============================================
if page == t('report'):
    st.title(t('report'))

    col1, col2 = st.columns([2, 1])

    with col1:
        # تنبيه الطوارئ
        st.markdown(f'<div class="alert">⚠️ {t("emergency")}</div>', unsafe_allow_html=True)

        # 🗺️ خريطة الحرم الجامعي
        st.markdown(f"**{t('map_title')}**")
        st.caption(t('map_help'))
        if os.path.exists(MAP_PATH):
            st.image(MAP_PATH, use_container_width=True)
        else:
            st.info("🗺️ campus_map.png")
        st.markdown(f"**{t('choose_list')}**")
        building = st.selectbox("building", ["Not specified"] + BUILDINGS, label_visibility="collapsed")

        with st.form("risk_form"):
            title = st.text_input(t('risk_title'))
            rtype = st.selectbox(t('risk_type'),
                [None, "Electrical Hazard", "Chemical Hazard", "Fire Hazard",
                 "Physical Hazard", "Poor Housekeeping", "Equipment Damage"],
                format_func=lambda x: t('ai_suggest') if x is None else v(x))
            room = st.text_input(t('location'))
            d1, d2 = st.columns(2)
            with d1: st.date_input(t('date'), date.today())
            with d2: st.time_input("Time")
            desc = st.text_area(t('description'), height=120)
            st.caption(t('privacy'))
            photo = st.file_uploader(t('attach'), type=["png", "jpg"])
            with st.expander(t('more_details')):
                st.selectbox("Floor", ["Ground", "1", "2", "3"])
                st.selectbox("Urgency", ["Low", "Medium", "High", "Immediate"])

            c1, c2 = st.columns(2)
            with c1: submitted = st.form_submit_button(t('submit'), use_container_width=True)
            with c2: st.form_submit_button(t('cancel'), use_container_width=True)

            if submitted:
                if title.strip() and len(desc.strip()) >= 15:
                    st.success(f"{t('success')} **RPT-2026-{date.today().day:04d}**")
                else:
                    st.error("⚠️ Please fill title and description (min 15 characters)")

    with col2:
        st.markdown("### 📋 My Recent Reports")
        st.info(t('no_reports'))

    demo_banner()

# ============================================
# 📋 تقاريري (User)
# ============================================
elif page == t('my_reports'):
    st.title(t('my_reports'))
    c1, c2, c3, c4 = st.columns(4)
    c1.metric(t('total'), "42")
    c2.metric(t('new'), "15")
    c3.metric(t('progress'), "18")
    c4.metric(t('resolved'), "9")
    st.markdown("---")
    st.info(t('no_reports'))

# ============================================
# 📋 التقارير (Admin - يرى كل البلاغات)
# ============================================
elif page == t('reports'):
    st.title(t('reports'))
    df = load_reports()
    c1, c2 = st.columns(2)
    fs = c1.selectbox(t('status'), ["All"] + list(df["Status"].unique()), format_func=v)
    fc = c2.selectbox(t('risk_type'), ["All"] + list(df["Risk Type"].unique()), format_func=v)
    rows = df[(fs == "All") | (df["Status"] == fs)]
    rows = rows[(fc == "All") | (df["Risk Type"] == fc)]
    show_table(rows)
    st.caption(f"{t('showing')} {len(rows)} {t('reports_word')}")
    demo_banner()

# ============================================
# 👥 المستخدمون (Admin)
# ============================================
elif page == t('users'):
    st.title(t('users'))
    users = pd.DataFrame({
        "Name": ["Ahmed Al Balushi", "Demo Admin", "Demo Electrical Officer",
                 "Demo HSE Officer", "Demo Maintenance Officer", "Demo Equipment Officer"],
        "Username": ["user1", "admin", "elec", "hse", "maint", "equip"],
        "Role": ["User", "Administrator", "Responsible Person",
                 "Responsible Person", "Responsible Person", "Responsible Person"],
        "Responsible Department": ["-", "-", "Facilities - Electrical",
                                   "Health & Safety Office", "Facilities & Maintenance",
                                   "Equipment Maintenance"]
    })
    st.dataframe(users, use_container_width=True, hide_index=True)
    st.button(t('del_user'))
    st.markdown("### " + t('add_user'))
    with st.container(border=True):
        c1, c2 = st.columns(2)
        with c1: st.text_input(t('full_name'))
        with c2: st.text_input(t('uname'))
        c1, c2, c3 = st.columns(3)
        with c1: st.text_input(t('password'), type="password")
        with c2: st.selectbox(t('role'), ["User", "Administrator", "Responsible Person"])
        with c3: st.selectbox(t('resp_dept'), ["None", "Facilities - Electrical", "Health & Safety Office",
                                               "Facilities & Maintenance", "Equipment Maintenance"])
        st.button(t('create'), type="primary")
    demo_banner()

# ============================================
# ⚙️ الإعدادات (Admin)
# ============================================
elif page == t('settings'):
    st.title(t('settings'))
    with st.container(border=True):
        st.subheader(t('ai_model'))
        st.info(t('ai_note'))
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Data", "synthetic")
        c2.metric("Rows", "1000")
        c3.metric("Macro-F1 (hold-out)", "1.00")
        c4.metric("Classes", "59")
        st.caption("TF-IDF(word+char) + LogisticRegression · group split by identical text")
        st.warning(t('synth_warn'))
        st.checkbox("Include demo rows (for testing the pipeline only)")
        st.metric("Verified rows", "0")
        st.dataframe(pd.DataFrame(), use_container_width=True)
        st.button(t('download'))
        c1, c2 = st.columns(2)
        with c1: st.button(t('train_verified'))
        with c2: st.button(t('train_syn'))
    demo_banner()

# ============================================
# 📥 التقارير المُسندة (المسؤول - حسب جهته)
# ============================================
elif page == t('assigned'):
    st.title(t('assigned'))
    df = load_reports()
    # ⭐ الفلتر: المسؤول يرى فقط بلاغات جهته
    allowed = DEPT_RISKS.get(st.session_state.user, [])
    mine = df[df["Risk Type"].isin(allowed)]

    tabs = st.tabs([t('tab_new'), t('tab_prog'), t('tab_done')])
    groups = [["Sent to Responsible"], ["In Progress"], ["Done"]]
    for tab, g in zip(tabs, groups):
        with tab:
            rs = mine[mine["Status"].isin(g)]
            if len(rs) == 0:
                st.info(t('no_reports'))
            else:
                show_table(rs)
                st.caption(f"{t('showing')} {len(rs)} {t('reports_word')}")
                # تفاصيل أول تقرير
                row = rs.iloc[0]
                st.markdown("### " + t('assigned_title'))
                with st.container(border=True):
                    for k, lbl in [("ID", "ID"), ("Title", t('risk_title')),
                                   ("Risk Type", t('risk_type')), ("Location", t('location')),
                                   ("Date", t('date')), ("Description", t('description'))]:
                        if k in row.index:
                            st.markdown(f'<div class="field-label">{lbl}</div>'
                                         f'<div class="field-val">{row[k]}</div>',
                                         unsafe_allow_html=True)
                # نموذج الرد (لا يظهر في تبويب Done)
                if g != ["Done"]:
                    st.markdown("### " + t('your_response'))
                    with st.container(border=True):
                        sol = st.text_area(t('solution'), height=100)
                        c1, c2, c3 = st.columns(3)
                        with c1: st.radio(t('status'), ["In Progress", "Done"], horizontal=True)
                        with c2: st.date_input(t('exp_date'))
                        with c3: st.file_uploader(t('evidence'), type=["png", "jpg"])
                        if st.button(t('send_admin'), type="primary") and sol.strip():
                            st.success(t('sent_ok'))
    demo_banner()

# ============================================
# 📜 السجل (المسؤول - Done + Closed)
# ============================================
elif page == t('history'):
    st.title(t('history'))
    df = load_reports()
    allowed = DEPT_RISKS.get(st.session_state.user, [])
    mine = df[df["Risk Type"].isin(allowed) & df["Status"].isin(["Done", "Closed"])]
    if len(mine) == 0:
        st.info(t('no_reports'))
    else:
        show_table(mine)
        st.caption(f"{t('showing')} {len(mine)} {t('reports_word')}")
        row = mine.iloc[0]
        st.markdown("### " + t('assigned_title'))
        with st.container(border=True):
            for k, lbl in [("ID", "ID"), ("Title", t('risk_title')),
                           ("Risk Type", t('risk_type')), ("Location", t('location')),
                           ("Date", t('date')), ("Description", t('description'))]:
                if k in row.index:
                    st.markdown(f'<div class="field-label">{lbl}</div>'
                                 f'<div class="field-val">{row[k]}</div>',
                                 unsafe_allow_html=True)
