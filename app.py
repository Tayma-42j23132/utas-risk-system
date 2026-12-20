import os
import streamlit as st
import pandas as pd
from datetime import date

# ============================================
# 🎨 إعدادات الصفحة والألوان الرسمية لـ UTAS
# ============================================
st.set_page_config(page_title="UTAS Risk Management", page_icon="🛡️", layout="wide")

NAVY = "#13317f"      # كحلي UTAS
ORANGE = "#f47b20"    # برتقالي UTAS
BG = "#f3f6fb"

# مسارات ملفات الأصول (الشعار والخريطة)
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
if "role" not in st.session_state:
    st.session_state.role = ""

# قراءة اللغة من رابط الصفحة (?lang=ar أو ?lang=en)
params = st.query_params
if "lang" in params and params["lang"] in ("en", "ar") and params["lang"] != st.session_state.lang:
    st.session_state.lang = params["lang"]
    st.rerun()

# ============================================
# 📚 قاموس الترجمة (عربي / إنجليزي)
# ============================================
T = {
    "sys_name": {"en": "Risk Management System", "ar": "نظام إدارة المخاطر"},
    "org": {"en": "University of Technology and Applied Sciences - Salalah",
            "ar": "جامعة التقنية والعلوم التطبيقية - صلالة"},
    "login": {"en": "Login", "ar": "تسجيل الدخول"},
    "username": {"en": "Username or Email", "ar": "اسم المستخدم أو البريد"},
    "password": {"en": "Password", "ar": "كلمة المرور"},
    "role": {"en": "Role", "ar": "الصلاحية"},
    "login_btn": {"en": "Login", "ar": "دخول"},
    "forgot": {"en": "Forgot password?", "ar": "نسيت كلمة المرور؟"},
    "visitor_btn": {"en": "Report a risk without logging in (visitor)",
                    "ar": "الإبلاغ عن خطر دون تسجيل (زائر)"},
    "logout": {"en": "Logout", "ar": "خروج"},
    "welcome": {"en": "Welcome", "ar": "مرحباً"},
    "report_risk": {"en": "Report a Risk", "ar": "إبلاغ عن خطر"},
    "my_reports": {"en": "My Reports", "ar": "تقاريري"},
    "reports": {"en": "Reports", "ar": "التقارير"},
    "users": {"en": "Users", "ar": "المستخدمون"},
    "settings": {"en": "Settings", "ar": "الإعدادات"},
    "assigned": {"en": "Assigned Reports", "ar": "التقارير المُسندة"},
    "history": {"en": "History", "ar": "السجل"},
    "track": {"en": "Track", "ar": "تتبع"},
    "tab_new": {"en": "New", "ar": "جديد"},
    "tab_prog": {"en": "In Progress", "ar": "قيد المعالجة"},
    "tab_done": {"en": "Done", "ar": "مكتمل"},
    "no_reports": {"en": "No reports match.", "ar": "لا توجد تقارير مطابقة."},
    "showing": {"en": "Showing", "ar": "عرض"},
    "reports_word": {"en": "reports", "ar": "تقارير"},
    "risk_title": {"en": "Risk Title", "ar": "عنوان الخطر"},
    "risk_type": {"en": "Risk Type", "ar": "نوع الخطر"},
    "ai_suggest": {"en": "Not sure - let the AI suggest", "ar": "غير متأكد - دع الذكاء يقترح"},
    "loc_dept": {"en": "Location / Department", "ar": "الموقع / القسم"},
    "date_time": {"en": "Date and Time", "ar": "التاريخ والوقت"},
    "risk_desc": {"en": "Risk Description", "ar": "وصف الخطر"},
    "privacy": {"en": "Do not write names or personal identifiers of other people in the description.",
                "ar": "لا تكتب أسماء أو بيانات شخصية لأشخاص آخرين في الوصف."},
    "attach": {"en": "Attach Image (Optional)", "ar": "إرفاق صورة (اختياري)"},
    "more_details": {"en": "Additional details (helps the AI)", "ar": "تفاصيل إضافية (تساعد الذكاء الاصطناعي)"},
    "submit": {"en": "Submit Report", "ar": "إرسال التقرير"},
    "cancel": {"en": "Cancel", "ar": "إلغاء"},
    "success": {"en": "Report submitted successfully. Tracking code:", "ar": "تم إرسال التقرير بنجاح. كود التتبع:"},
    "emergency": {"en": "If there is an immediate danger to life (fire, gas leak, electric shock), call the emergency number / campus security FIRST. This form is not an emergency line.",
                  "ar": "إذا كان هناك خطر فوري على الحياة (حريق، تسرب غاز، صدمة كهربائية)، اتصل برقم الطوارئ / أمن الجامعة أولاً. هذا النموذج ليس خط طوارئ."},
    "demo_banner": {"en": "DEMO DATA: all reports and accounts shown are sample data, not real incidents.",
                    "ar": "بيانات تجريبية: جميع التقارير والحسابات المعروضة هي بيانات عينة وليست حوادث حقيقية."},
    "map_title": {"en": "Location on campus (optional)", "ar": "الموقع في الحرم (اختياري)"},
    "map_help": {"en": "Click a numbered building on the map, or choose it from the list. You can skip this.",
                 "ar": "اضغط على مبنى مرقّم في الخريطة، أو اختره من القائمة. يمكنك تجاوز هذه الخطوة."},
    "choose_list": {"en": "Or choose from the list", "ar": "أو اختر من القائمة"},
    "assigned_title": {"en": "Assigned Report", "ar": "التقرير المُسند"},
    "your_response": {"en": "Your Response", "ar": "ردك"},
    "solution": {"en": "Solution / Actions Taken", "ar": "الحل / الإجراءات المتخذة"},
    "status": {"en": "Status", "ar": "الحالة"},
    "exp_date": {"en": "Expected Completion Date", "ar": "تاريخ الانتهاء المتوقع"},
    "evidence": {"en": "Attach Evidence (Optional)", "ar": "إرفاق دليل (اختياري)"},
    "send_admin": {"en": "Send to Admin", "ar": "إرسال للإدارة"},
    "sent_ok": {"en": "Response sent to administrator!", "ar": "تم إرسال الرد للإدارة!"},
    "id_col": {"en": "ID", "ar": "المعرف"},
    "title_col": {"en": "Title", "ar": "العنوان"},
    "type_col": {"en": "Risk Type", "ar": "نوع الخطر"},
    "loc_col": {"en": "Location", "ar": "الموقع"},
    "by_col": {"en": "Reported By", "ar": "المُبلِّغ"},
    "date_col": {"en": "Date", "ar": "التاريخ"},
    "status_col": {"en": "Status", "ar": "الحالة"},
    "desc_col": {"en": "Description", "ar": "الوصف"},
    "visitor": {"en": "Visitor", "ar": "زائر"},
    "add_user": {"en": "Add user", "ar": "إضافة مستخدم"},
    "full_name": {"en": "Full name", "ar": "الاسم الكامل"},
    "uname": {"en": "Username", "ar": "اسم المستخدم"},
    "del_user": {"en": "Delete selected user", "ar": "حذف المستخدم المحدد"},
    "create": {"en": "Create", "ar": "إنشاء"},
    "resp_dept": {"en": "Responsible Department", "ar": "القسم المسؤول"},
    "ai_model": {"en": "AI model & training data", "ar": "نموذج الذكاء الاصطناعي وبيانات التدريب"},
    "ai_note": {"en": "Only human-verified, real reports should be used for training. Demo rows are excluded by default.",
                "ar": "يجب استخدام التقارير الحقيقية المُحققة يدوياً فقط للتدريب. صفوف الديمو مستثناة افتراضياً."},
    "synth_warn": {"en": "Trained on SYNTHETIC sample data (supervisor file), not real incidents. Scores prove the pipeline only; do not quote them as real accuracy.",
                   "ar": "تم التدريب على بيانات تجريبية (ملف المشرف)، وليست حوادث حقيقية. النتائج تثبت عمل النظام فقط؛ لا تُعتبر دقة حقيقية."},
    "download": {"en": "Download Excel", "ar": "تنزيل Excel"},
    "train_verified": {"en": "Train model on verified data", "ar": "تدريب النموذج على بيانات محققة"},
    "train_syn": {"en": "Re-train on the synthetic sample dataset", "ar": "إعادة التدريب على البيانات التجريبية"},
    "track_title": {"en": "Track a report", "ar": "تتبع تقرير"},
    "track_code": {"en": "Tracking code", "ar": "كود التتبع"},
    "not_found": {"en": "Report not found.", "ar": "التقرير غير موجود."},
}

def t(key):
    """إرجاع النص حسب اللغة الحالية"""
    return T.get(key, {}).get(st.session_state.lang, key)

def v(text):
    """ترجمة قيم ثابتة (حالات وأنواع المخاطر)"""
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
    # بيانات احتياطية إذا لم يوجد الملف
    return pd.DataFrame({
        "ID": ["RPT-DEMO-001"], "Title": ["Sample"], "Risk Type": ["Fire Hazard"],
        "Location": ["Lab"], "Reported By": ["Visitor"], "Date": ["01 Jan 2026"],
        "Status": ["New"], "Description": ["Sample description."]
    })

@st.cache_data
def load_users():
    return pd.DataFrame({
        "Name": ["Ahmed Al Balushi", "Demo Admin", "Demo Electrical Officer",
                 "Demo HSE Officer", "Demo Maintenance Officer", "Demo Equipment Officer"],
        "Username": ["user1", "admin", "elec", "hse", "maint", "equip"],
        "Role": ["User", "Administrator", "Responsible Person",
                 "Responsible Person", "Responsible Person", "Responsible Person"],
        "Responsible Department": ["-", "-", "Facilities - Electrical",
                                   "Health & Safety Office", "Facilities & Maintenance",
                                   "Equipment Maintenance"]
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
    "Mechanical Workshop", "Multi-Purpose Building", "Student Parking Area",
    "Staff Parking Area", "Support Centre", "Other facilities",
]

# ============================================
# 💄 CSS - تصميم مطابق للصور مع RTL/LTR
# ============================================
def css():
    rtl = st.session_state.lang == "ar"
    dir_css = "direction: rtl; text-align: right;" if rtl else "direction: ltr; text-align: left;"
    border_side = "border-right" if rtl else "border-left"
    return f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700&display=swap');
    * {{ font-family: 'Cairo', sans-serif; }}
    html, body, [data-testid="stAppViewContainer"], [data-testid="stSidebar"] {{ {dir_css} }}
    [data-testid="stAppViewContainer"] {{ background: {BG}; }}
    header[data-testid="stHeader"] {{ display: none; }}
    .block-container {{ padding-top: 7rem; }}

    /* الشريط العلوي الكحلي الثابت */
    .st-key-topbar {{
        position: fixed; top: 0; left: 0; right: 0; z-index: 1000;
        background: {NAVY}; padding: .7rem 2rem; color: #fff;
        box-shadow: 0 2px 8px rgba(0,0,0,.25);
    }}
    .st-key-topbar * {{ color: #fff; }}
    .brand {{ font-size: 1.6rem; font-weight: 800; letter-spacing: 1px; }}
    .brand-sub b {{ font-size: 1rem; }}
    .brand-sub span {{ font-size: .78rem; opacity: .9; display: block; }}

    /* روابط اللغة (ع / en) */
    .lang-link {{
        color: #fff; text-decoration: none; font-weight: 700;
        font-size: 1rem; margin: 0 6px; padding: 4px 10px;
        border-radius: 6px;
    }}
    .lang-link.active {{ background: {ORANGE}; color: #fff; }}
    .lang-link:not(.active):hover {{ background: rgba(255,255,255,.15); }}

    /* الشريط الجانبي */
    [data-testid="stSidebar"] {{
        background: {BG}; border-{("left" if rtl else "right")}: 1px solid #e3e9f5;
        top: 4.4rem; height: calc(100vh - 4.4rem);
    }}
    [data-testid="stSidebarNavLink"] {{ border-radius: 8px; padding: .7rem 1rem; font-weight: 600; }}
    [data-testid="stSidebarNavLink"][aria-current="page"] {{
        background: {NAVY}; {border_side}: 5px solid {ORANGE};
    }}
    [data-testid="stSidebarNavLink"][aria-current="page"] span {{ color: #fff !important; }}

    /* الأزرار */
    .stButton > button, .stFormSubmitButton > button {{
        background: {ORANGE}; color: #fff; border: none;
        border-radius: 8px; font-weight: 600;
    }}
    .stButton > button:hover, .stFormSubmitButton > button:hover {{
        background: #e06a10; color: #fff;
    }}

    /* التبويبات - النشط برتقالي */
    .stTabs [data-baseweb="tab"] {{ font-weight: 600; }}
    .stTabs [aria-selected="true"] {{ color: {ORANGE} !important; border-bottom-color: {ORANGE} !important; }}

    h1, h2, h3 {{ color: #111; }}

    /* تنبيه الطوارئ */
    .alert {{
        border-{("right" if rtl else "left")}: 5px solid #c62828;
        background: #fdecea; padding: 10px 14px; border-radius: 6px;
        margin: 8px 0; color: #611a15;
    }}
    /* بانر الديمو */
    .demo {{
        background: #fff4e5; border: 1px solid #ffb74d; padding: 8px 14px;
        border-radius: 8px; font-size: .85rem; color: #5d4037; margin-top: 1rem;
    }}
    /* شارات الحالة */
    .chip {{ display: inline-block; padding: 3px 14px; border-radius: 14px; font-weight: 600; font-size: .82rem; }}

    /* بطاقات الحقول (Assigned Report / Your Response) */
    .field-label {{ font-weight: 700; font-size: .85rem; margin-top: .5rem; color: #222; }}
    .field-val {{ font-size: .92rem; color: #333; margin-bottom: .3rem; }}
</style>
"""

st.markdown(css(), unsafe_allow_html=True)

# شارات الحالة بالألوان
CHIP = {"New": ("#e3f0ff", "#1a5fb4"), "Sent to Responsible": ("#dbe9ff", "#13317f"),
        "In Progress": ("#ffe9d6", "#c25e00"), "Done": ("#dff5e3", "#1e7a34"),
        "Closed": ("#e6e8ec", "#444"), "Returned": ("#fde2e1", "#b3261e")}

def chip(status):
    bg, fg = CHIP.get(status, ("#eee", "#333"))
    return f'<span class="chip" style="background:{bg};color:{fg}">{v(status)}</span>'

# ============================================
# 🖼️ الشريط العلوي: الشعار + اللغة كرابط + المستخدم
# ============================================
def topbar():
    with st.container(key="topbar"):
        c1, c2, c3, c4, c5 = st.columns([4, 1.2, 1.2, 2, 1], vertical_alignment="center")
        with c1:
            if os.path.exists(LOGO_PATH):
                c1a, c1b = st.columns([1, 4], vertical_alignment="center")
                with c1a:
                    st.image(LOGO_PATH, width=46)
                with c1b:
                    st.markdown(f'<span class="brand">UTAS</span> '
                                f'<span class="brand-sub"><b>{t("sys_name")}</b>'
                                f'<span>{t("org")}</span></span>', unsafe_allow_html=True)
            else:
                st.markdown(f'<span class="brand">UTAS</span> '
                            f'<span class="brand-sub"><b>{t("sys_name")}</b>'
                            f'<span>{t("org")}</span></span>', unsafe_allow_html=True)
        with c2:
            st.markdown(f'<a class="lang-link {"active" if st.session_state.lang=="en" else ""}" '
                        f'href="?lang=en" target="_top">EN</a>', unsafe_allow_html=True)
        with c3:
            st.markdown(f'<a class="lang-link {"active" if st.session_state.lang=="ar" else ""}" '
                        f'href="?lang=ar" target="_top">ع</a>', unsafe_allow_html=True)
        with c4:
            if st.session_state.logged:
                st.markdown(f"**{st.session_state.get('name','User')}**")
            elif st.session_state.get("guest"):
                st.markdown(f"**{t('visitor')}**")
        with c5:
            if st.session_state.logged or st.session_state.get("guest"):
                if st.button(t("logout"), key="logout"):
                    st.session_state.logged = False
                    st.session_state["guest"] = False
                    st.rerun()

def demo_banner():
    st.markdown(f'<div class="demo">{t("demo_banner")}</div>', unsafe_allow_html=True)

# ============================================
# 🔐 صفحة تسجيل الدخول (مع الشعار الكبير)
# ============================================
def page_login():
    topbar()
    c1, c2 = st.columns([1.1, 1], vertical_alignment="center")
    with c1:
        if os.path.exists(LOGO_PATH):
            st.image(LOGO_PATH, use_container_width=True)
        else:
            st.markdown(f"<h1 style='color:{NAVY};text-align:center;'>🏛️ {t('org')}</h1>",
                        unsafe_allow_html=True)
    with c2:
        with st.container(border=True):
            st.subheader(t("login"))
            with st.form("login", border=False):
                un = st.text_input(t("username"))
                pw = st.text_input(t("password"), type="password")
                role = st.selectbox(t("role"), ["user", "admin", "responsible"],
                                    format_func=lambda x: {"user": t("role") + ": " + T["role_user"]["en"],
                                                           "admin": T["sys_name"]["en"],
                                                           "responsible": T["assigned"]["en"]}[x]
                                    if False else {"user": "User", "admin": "Administrator",
                                                   "responsible": "Responsible Person"}[x])
                go = st.form_submit_button(t("login_btn"), type="primary", use_container_width=True)
            if go:
                # التحقق من الحسابات التجريبية
                DEMO = {"user1": ("user123", "user"), "admin": ("admin123", "admin"),
                        "elec": ("resp123", "responsible"), "hse": ("resp123", "responsible"),
                        "maint": ("resp123", "responsible"), "equip": ("resp123", "responsible")}
                if un in DEMO and DEMO[un][0] == pw:
                    st.session_state.logged = True
                    st.session_state.user = un
                    st.session_state.role = DEMO[un][1]
                    st.session_state.name = {"user1": "Ahmed Al Balushi", "admin": "Demo Admin",
                                             "elec": "Demo Electrical Officer", "hse": "Demo HSE Officer",
                                             "maint": "Demo Maintenance Officer",
                                             "equip": "Demo Equipment Officer"}[un]
                    st.rerun()
                else:
                    st.error("⚠️")
            if st.button(t("forgot"), type="tertiary"):
                st.info("ℹ️")
            if st.button(t("visitor_btn"), use_container_width=True):
                st.session_state["guest"] = True
                st.rerun()
    st.caption("Demo: user1/user123 · admin/admin123 · elec|hse|maint|equip/resp123")
    demo_banner()

# ============================================
# ⚠️ صفحة الإبلاغ (مع الخريطة)
# ============================================
def page_report():
    topbar()
    st.title(t("report_risk"))
    left, right = st.columns([3, 1])
    with left, st.container(border=True):
        st.markdown(f'<div class="alert">{t("emergency")}</div>', unsafe_allow_html=True)

        # 🗺️ خريطة الحرم الجامعي
        st.markdown(f"**{t('map_title')}**")
        st.caption(t("map_help"))
        if os.path.exists(MAP_PATH):
            st.image(MAP_PATH, use_container_width=True)
        else:
            st.info("🗺️ campus_map.png")
        st.markdown(f"**{t('choose_list')}**")
        building = st.selectbox("building", ["Not specified"] + BUILDINGS,
                                label_visibility="collapsed")

        with st.form("report_form"):
            title = st.text_input(t("risk_title"))
            rtype = st.selectbox(t("risk_type"), [None] + list(DEPT_RISKS.keys() and
                ["Chemical Hazard", "Fire Hazard", "Electrical Hazard",
                 "Equipment Damage", "Poor Housekeeping", "Physical Hazard"]),
                format_func=lambda x: t("ai_suggest") if x is None else v(x))
            room = st.text_input(t("loc_dept"))
            d1, d2 = st.columns(2)
            day = d1.date_input(t("date_time"), value=date.today())
            tm = d2.time_input(" ", label_visibility="hidden")
            desc = st.text_area(t("risk_desc"), height=120)
            st.caption(t("privacy"))
            photo = st.file_uploader(t("attach"), type=["png", "jpg", "jpeg"])
            with st.expander(t("more_details")):
                st.selectbox("Floor", ["Ground", "1", "2", "3"])
                st.selectbox("Urgency", ["Low", "Medium", "High", "Immediate"])
            b1, b2, _ = st.columns([1.2, 1, 3])
            ok = b1.form_submit_button(t("submit"), type="primary")
            b2.form_submit_button(t("cancel"))
        if ok:
            if title.strip() and len(desc.strip()) >= 15:
                st.success(f"{t('success')} **RPT-2026-{date.today().day:04d}**")
            else:
                st.error("⚠️")
    with right, st.container(border=True):
        st.subheader(t("my_reports"))
        st.info(t("no_reports"))
    demo_banner()

# ============================================
# 📋 صفحة تقاريري (User)
# ============================================
def page_myreports():
    topbar()
    st.title(t("my_reports"))
    st.info(t("no_reports"))

# ============================================
# 📋 صفحة تتبع الزائر
# ============================================
def page_track():
    topbar()
    st.title(t("track_title"))
    code = st.text_input(t("track_code"), placeholder="RPT-DEMO-001")
    if code:
        df = load_reports()
        r = df[df["ID"] == code.strip()]
        if len(r) == 0:
            st.warning(t("not_found"))
        else:
            row = r.iloc[0]
            st.markdown(chip(row["Status"]), unsafe_allow_html=True)
            st.markdown(f"**{row['Title']}**")
            st.write(row.get("Description", ""))

# ============================================
# 📊 صفحة التقارير (Admin - يرى الكل)
# ============================================
def page_reports():
    topbar()
    st.title(t("reports"))
    df = load_reports()
    c1, c2 = st.columns(2)
    fs = c1.selectbox("Status", ["All"] + list(df["Status"].unique()))
    fc = c2.selectbox("Category", ["All"] + list(df["Risk Type"].unique()))
    rows = df[(fs == "All") | (df["Status"] == fs)]
    rows = rows[(fc == "All") | (df["Risk Type"] == fc)]
    show_table(rows)
    st.caption(f"{t('showing')} {len(rows)} {t('reports_word')}")
    demo_banner()

def show_table(df):
    out = df.copy()
    cols = {}
    if "ID" in out.columns: cols["ID"] = t("id_col")
    if "Title" in out.columns: cols["Title"] = t("title_col")
    if "Risk Type" in out.columns: cols["Risk Type"] = t("type_col")
    if "Location" in out.columns: cols["Location"] = t("loc_col")
    if "Reported By" in out.columns: cols["Reported By"] = t("by_col")
    if "Date" in out.columns: cols["Date"] = t("date_col")
    if "Status" in out.columns:
        out["Status"] = out["Status"].map(v)
        cols["Status"] = t("status_col")
    out = out.rename(columns=cols)
    st.dataframe(out, use_container_width=True, hide_index=True)

# ============================================
# 📥 صفحة التقارير المُسندة (المسؤول - حسب جهته)
# ============================================
def page_assigned():
    topbar()
    st.title(t("assigned"))
    df = load_reports()
    # ⭐ الفلتر حسب جهة المسؤول
    user = st.session_state.get("user", "")
    allowed = DEPT_RISKS.get(user, [])
    mine = df[df["Risk Type"].isin(allowed)]
    # المسؤول يرى فقط ما تم إسناد له (ليس New)
    mine = mine[mine["Status"].isin(["Sent to Responsible", "In Progress", "Done"])]

    tabs = st.tabs([t("tab_new"), t("tab_prog"), t("tab_done")])
    groups = [["Sent to Responsible"], ["In Progress"], ["Done"]]
    for tab, g in zip(tabs, groups):
        with tab:
            rs = mine[mine["Status"].isin(g)]
            if len(rs) == 0:
                st.info(t("no_reports"))
            else:
                show_table(rs)
                st.caption(f"{t('showing')} {len(rs)} {t('reports_word')}")
                # عرض تفاصيل أول تقرير + نموذج الرد
                row = rs.iloc[0]
                st.markdown("### " + t("assigned_title"))
                with st.container(border=True):
                    for k, lbl in [("ID", t("id_col")), ("Title", t("title_col")),
                                   ("Risk Type", t("type_col")), ("Location", t("loc_col")),
                                   ("Date", t("date_col")), ("Description", t("desc_col"))]:
                        if k in row.index:
                            st.markdown(f'<div class="field-label">{lbl}</div>'
                                         f'<div class="field-val">{row[k]}</div>',
                                         unsafe_allow_html=True)
                if g != ["Done"]:
                    st.markdown("### " + t("your_response"))
                    with st.container(border=True):
                        sol = st.text_area(t("solution"), height=100)
                        c1, c2, c3 = st.columns(3)
                        st.radio(t("status"), ["In Progress", "Done"], horizontal=True)
                        st.date_input(t("exp_date"))
                        st.file_uploader(t("evidence"), type=["png", "jpg"])
                        if st.button(t("send_admin"), type="primary") and sol.strip():
                            st.success(t("sent_ok"))
    demo_banner()

# ============================================
# 📜 صفحة السجل (المسؤول - Done + Closed)
# ============================================
def page_history():
    topbar()
    st.title(t("history"))
    df = load_reports()
    user = st.session_state.get("user", "")
    allowed = DEPT_RISKS.get(user, [])
    mine = df[df["Risk Type"].isin(allowed) & df["Status"].isin(["Done", "Closed"])]
    if len(mine) == 0:
        st.info(t("no_reports"))
    else:
        show_table(mine)
        st.caption(f"{t('showing')} {len(mine)} {t('reports_word')}")
        row = mine.iloc[0]
        st.markdown("### " + t("assigned_title"))
        with st.container(border=True):
            for k, lbl in [("ID", t("id_col")), ("Title", t("title_col")),
                           ("Risk Type", t("type_col")), ("Location", t("loc_col")),
                           ("Date", t("date_col")), ("Description", t("desc_col"))]:
                if k in row.index:
                    st.markdown(f'<div class="field-label">{lbl}</div>'
                                f'<div class="field-val">{row[k]}</div>',
                                unsafe_allow_html=True)

# ============================================
# 👥 صفحة المستخدمين (Admin)
# ============================================
def page_users():
    topbar()
    st.title(t("users"))
    users = load_users()
    st.dataframe(users, use_container_width=True, hide_index=True)
    st.button(t("del_user"))
    st.markdown("### " + t("add_user"))
    with st.container(border=True):
        c1, c2 = st.columns(2)
        c1.text_input(t("full_name"))
        c2.text_input(t("uname"))
        c1, c2, c3 = st.columns(3)
        c1.text_input(t("password"), type="password")
        c2.selectbox(t("role"), ["User", "Administrator", "Responsible Person"])
        c3.selectbox(t("resp_dept"), ["None", "Facilities - Electrical", "Health & Safety Office",
                                      "Facilities & Maintenance", "Equipment Maintenance"])
        st.button(t("create"), type="primary")
    demo_banner()

# ============================================
# ⚙️ صفحة الإعدادات (Admin)
# ============================================
def page_settings():
    topbar()
    st.title(t("settings"))
    with st.container(border=True):
        st.subheader(t("ai_model"))
        st.info(t("ai_note"))
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Data", "synthetic"); c2.metric("Rows", "1000")
        c3.metric("Macro-F1 (hold-out)", "1.00"); c4.metric("Classes", "59")
        st.caption("TF-IDF(word+char) + LogisticRegression · group split by identical text")
        st.warning(t("synth_warn"))
        st.checkbox("Include demo rows (for testing the pipeline only)")
        st.metric("Verified rows", "0")
        st.dataframe(pd.DataFrame(), use_container_width=True)
        st.button(t("download"))
        c1, c2 = st.columns(2)
        c1.button(t("train_verified"))
        c2.button(t("train_syn"))
    demo_banner()

# ============================================
# 🧭 التنقل حسب الدور
# ============================================
P = st.Page
if st.session_state.logged and st.session_state.role == "admin":
    # 👨‍💼 المدير: كل التقارير + المستخدمون + الإعدادات
    pages = [P(page_reports, title=t("reports"), url_path="reports", default=True),
             P(page_users, title=t("users"), url_path="users"),
             P(page_settings, title=t("settings"), url_path="settings")]
elif st.session_state.logged and st.session_state.role == "responsible":
    # 🔧 المسؤول: التقارير المُسندة لجهته + السجل
    pages = [P(page_assigned, title=t("assigned"), url_path="assigned", default=True),
             P(page_history, title=t("history"), url_path="history")]
elif st.session_state.logged:
    # 👤 المستخدم: إبلاغ + تقاريري
    pages = [P(page_report, title=t("report_risk"), url_path="report", default=True),
             P(page_myreports, title=t("my_reports"), url_path="myreports")]
elif st.session_state.get("guest"):
    # 🧍 الزائر: إبلاغ + تتبع
    pages = [P(page_report, title=t("report_risk"), url_path="report", default=True),
             P(page_track, title=t("track"), url_path="track")]
else:
    # 🔐 تسجيل الدخول
    pages = [P(page_login, title=t("login"), url_path="login", default=True)]

st.navigation(pages).run()
