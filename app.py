import streamlit as st
import pandas as pd
from datetime import date, datetime

# ============================================
# 🎨 إعدادات الصفحة
# ============================================
st.set_page_config(page_title="UTAS Risk Management", page_icon="🛡️", layout="wide")

# ألوان UTAS الرسمية
NAVY = "#13317f"
ORANGE = "#f47b20"
BG = "#f7f9fc"

# ============================================
# 🌐 تهيئة اللغة (الإنجليزية افتراضية)
# ============================================
if "lang" not in st.session_state:
    st.session_state.lang = "en"
if "logged" not in st.session_state:
    st.session_state.logged = False

# ============================================
# 📚 قاموس الترجمة
# ============================================
T = {
    "sys_name": {"en": "UTAS Risk Management System", "ar": "نظام إدارة المخاطر"},
    "org": {"en": "University of Technology and Applied Sciences - Salalah", "ar": "جامعة العلوم التطبيقية والتقنية - صلالة"},
    "login": {"en": "🔐 Login", "ar": "🔐 تسجيل الدخول"},
    "username": {"en": "Username or Email", "ar": "اسم المستخدم أو البريد"},
    "password": {"en": "Password", "ar": "كلمة المرور"},
    "role": {"en": "Role", "ar": "الصلاحية"},
    "login_btn": {"en": "Login", "ar": "دخول"},
    "logout": {"en": "Logout", "ar": "خروج"},
    "welcome": {"en": "Welcome", "ar": "مرحباً"},
    "demo": {"en": "💡 Demo: admin/admin123 · user1/user123 · elec/resp123", "ar": "💡 للتجربة: admin/admin123 · user1/user123 · elec/resp123"},
    "switch_lang": {"en": "عربي", "ar": "EN"},
    "role_user": {"en": "User", "ar": "مستخدم"},
    "role_admin": {"en": "Administrator", "ar": "مدير نظام"},
    "role_resp": {"en": "Responsible Person", "ar": "شخص مسؤول"},
    "report_risk": {"en": "Report a Risk", "ar": "إبلاغ عن خطر"},
    "my_reports": {"en": "My Reports", "ar": "تقاريري"},
    "reports": {"en": "Reports", "ar": "التقارير"},
    "users": {"en": "Users", "ar": "المستخدمون"},
    "settings": {"en": "Settings", "ar": "الإعدادات"},
    "assigned": {"en": "Assigned Reports", "ar": "التقارير المُسندة"},
    "history": {"en": "History", "ar": "السجل"},
    "new": {"en": "New", "ar": "جديد"},
    "in_progress": {"en": "In Progress", "ar": "قيد المعالجة"},
    "done": {"en": "Done", "ar": "مكتمل"},
    "no_reports": {"en": "No reports match.", "ar": "لا توجد تقارير."},
    "demo_banner": {"en": "DEMO DATA: all reports and accounts shown are sample data, not real incidents.", "ar": "بيانات تجريبية: جميع التقارير والحسابات المعروضة هي بيانات عينة وليست حوادث حقيقية."},
    "risk_title": {"en": "Risk Title", "ar": "عنوان الخطر"},
    "risk_type": {"en": "Risk Type", "ar": "نوع الخطر"},
    "location": {"en": "Location", "ar": "الموقع"},
    "date": {"en": "Date", "ar": "التاريخ"},
    "description": {"en": "Description", "ar": "الوصف"},
    "reported_by": {"en": "Reported By", "ar": "المُبلِّغ"},
    "status": {"en": "Status", "ar": "الحالة"},
    "solution": {"en": "Solution / Actions Taken", "ar": "الحل / الإجراءات المتخذة"},
    "exp_date": {"en": "Expected Completion Date", "ar": "تاريخ الانتهاء المتوقع"},
    "evidence": {"en": "Attach Evidence (Optional)", "ar": "إرفاق دليل (اختياري)"},
    "send_admin": {"en": "Send to Admin", "ar": "إرسال للإدارة"},
    "submit": {"en": "Submit Report", "ar": "إرسال التقرير"},
    "cancel": {"en": "Cancel", "ar": "إلغاء"},
    "success": {"en": "✅ Report submitted!", "ar": "✅ تم الإرسال!"},
}

def t(key):
    return T.get(key, {}).get(st.session_state.lang, key)

def switch_lang():
    st.session_state.lang = "ar" if st.session_state.lang == "en" else "en"
    st.rerun()

# ============================================
# 💄 CSS (مطابق للصور)
# ============================================
def get_css():
    rtl = "rtl" if st.session_state.lang == "ar" else "ltr"
    return f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;700&display=swap');
    * {{ font-family: 'Cairo', sans-serif; }}
    html, body, [data-testid="stAppViewContainer"] {{ direction: {rtl}; }}
    [data-testid="stAppViewContainer"] {{ background: {BG}; }}
    header[data-testid="stHeader"] {{ display: none; }}
    
    /* الشريط العلوي */
    .topbar {{
        background: {NAVY}; color: white; padding: 14px 30px;
        display: flex; justify-content: space-between; align-items: center;
        position: fixed; top: 0; left: 0; right: 0; z-index: 1000;
        box-shadow: 0 2px 8px rgba(0,0,0,0.2);
    }}
    .topbar-logo {{ font-size: 1.5rem; font-weight: 800; }}
    .topbar-logo span {{ font-size: 0.85rem; opacity: 0.9; display: block; }}
    .topbar-right {{ display: flex; align-items: center; gap: 20px; }}
    .topbar-user {{ font-weight: 600; }}
    .logout-btn {{
        background: {ORANGE}; color: white; border: none;
        padding: 8px 20px; border-radius: 6px; font-weight: 600;
        cursor: pointer;
    }}
    .lang-btn {{
        background: transparent; color: white; border: 1px solid white;
        padding: 4px 12px; border-radius: 4px; cursor: pointer;
    }}
    .lang-btn.active {{ background: {ORANGE}; border-color: {ORANGE}; }}
    
    /* الشريط الجانبي */
    [data-testid="stSidebar"] {{
        background: {BG}; border-right: 1px solid #e0e0e0;
        padding-top: 80px;
    }}
    .sidebar-item {{
        padding: 12px 20px; margin: 4px 10px;
        border-radius: 8px; cursor: pointer;
        font-weight: 600; color: #333;
    }}
    .sidebar-item.active {{
        background: {NAVY}; color: white;
        border-left: 4px solid {ORANGE};
    }}
    
    /* المحتوى */
    .main-content {{ padding-top: 80px; padding-left: 20px; padding-right: 20px; }}
    
    /* التبويبات */
    .tabs {{ display: flex; gap: 20px; margin-bottom: 20px; border-bottom: 2px solid #e0e0e0; }}
    .tab {{
        padding: 10px 20px; cursor: pointer;
        color: #666; font-weight: 600;
    }}
    .tab.active {{
        color: {ORANGE}; border-bottom: 3px solid {ORANGE};
    }}
    
    /* الجدول */
    .data-table {{
        width: 100%; border-collapse: collapse;
        background: white; border-radius: 8px; overflow: hidden;
        box-shadow: 0 2px 8px rgba(0,0,0,0.05);
    }}
    .data-table th {{
        background: #f5f5f5; padding: 12px;
        text-align: left; font-weight: 600;
        border-bottom: 2px solid #e0e0e0;
    }}
    .data-table td {{
        padding: 12px; border-bottom: 1px solid #f0f0f0;
    }}
    .data-table tr.selected {{ background: #fff4e5; }}
    .data-table tr:hover {{ background: #fafafa; }}
    
    /* البطاقات */
    .card {{
        background: white; padding: 20px; border-radius: 8px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.05);
        margin-bottom: 20px;
    }}
    .card h3 {{ color: {NAVY}; margin-top: 0; }}
    
    /* الأزرار */
    .btn-primary {{
        background: {ORANGE}; color: white; border: none;
        padding: 10px 24px; border-radius: 6px;
        font-weight: 600; cursor: pointer;
    }}
    .btn-secondary {{
        background: white; color: #333; border: 1px solid #ddd;
        padding: 10px 24px; border-radius: 6px;
        font-weight: 600; cursor: pointer;
    }}
    
    /* الشارات */
    .badge {{
        display: inline-block; padding: 4px 12px;
        border-radius: 12px; font-size: 0.85rem; font-weight: 600;
    }}
    .badge-new {{ background: #e3f0ff; color: #1a5fb4; }}
    .badge-progress {{ background: #ffe9d6; color: #c25e00; }}
    .badge-done {{ background: #dff5e3; color: #1e7a34; }}
    .badge-closed {{ background: #e6e8ec; color: #444; }}
    .badge-sent {{ background: #dbe9ff; color: #13317f; }}
    
    /* تنبيه الديمو */
    .demo-banner {{
        background: #fff8f0; border: 1px solid #ffd8a8;
        padding: 10px 16px; border-radius: 8px;
        color: #5d4037; font-size: 0.9rem;
        margin-top: 20px;
    }}
    
    h1, h2, h3 {{ color: #111; }}
</style>
"""

st.markdown(get_css(), unsafe_allow_html=True)

# ============================================
# 📊 البيانات التجريبية
# ============================================
@st.cache_data
def load_reports():
    return pd.DataFrame({
        "ID": ["RPT-DEMO-003", "RPT-DEMO-005", "RPT-DEMO-009", "RPT-DEMO-011", "RPT-DEMO-012", "RPT-DEMO-014", "RPT-DEMO-015", "RPT-DEMO-017", "RPT-DEMO-018", "RPT-DEMO-020"],
        "Title": ["Chemical spill on the bench in the lab", "Cables on the floor behind the instructor desk", "Poor lighting in the stairs", "Gas smell near the lab storage room", "Rust and corrosion on the old equipment frame", "Smoke detector not working in the library hall", "Strong fumes in the lab", "انسكاب مادة كيميائية في المختبر", "أسلاك مكشوفة خلف السبورة في القاعة", "المكيف لا يعمل والحرارة عالية جداً"],
        "Risk Type": ["CH - Chemical Hazard", "HK - Poor Housekeeping", "PH - Physical Hazard", "FH - Fire Hazard", "ED - Equipment Damage", "FH - Fire Hazard", "CH - Chemical Hazard", "CH - Chemical Hazard", "EH - Electrical Hazard", "PH - Physical Hazard"],
        "Location": ["Administration & Finance (Bldg. #1)", "Multi-Purpose Building", "Administration & Finance (Bldg. #1)", "Career Guidance Building", "Information Technology Building (I.T.)", "Mechanical Workshop", "Business Studies Building (BUSS.)", "Administration & Finance (Bldg. #1)", "Information Technology Building (I.T.)", "Library (inside I.T. Building)"],
        "Reported By": ["Visitor", "Visitor", "Visitor", "Visitor", "Visitor", "Visitor", "Visitor", "Visitor", "Visitor", "Visitor"],
        "Date": ["14 Nov 2026", "15 Nov 2026", "18 Nov 2026", "13 Nov 2026", "11 Nov 2026", "23 Nov 2026", "19 Dec 2026", "25 Nov 2026", "12 Dec 2026", "11 Nov 2026"],
        "Status": ["Sent to Responsible", "Sent to Responsible", "Done", "Done", "Closed", "In Progress", "Done", "Closed", "Sent to Responsible", "Done"],
        "Description": ["Chemical spill on the bench in the lab, strong smell, no label on the bottle.", "Cables on the floor behind the instructor desk, trip hazard.", "Poor lighting in the stairs area.", "Gas smell near the lab storage room.", "Rust and corrosion on the old equipment frame.", "Smoke detector not working in the library hall.", "Strong fumes in the lab.", "انسكاب مادة كيميائية في المختبر.", "أسلاك مكشوفة خلف السبورة في القاعة.", "المكيف لا يعمل والحرارة عالية جداً في المعمل."]
    })

@st.cache_data
def load_users():
    return pd.DataFrame({
        "Name": ["Ahmed Al Balushi", "Demo Admin", "Demo Electrical Officer", "Demo HSE Officer", "Demo Maintenance Officer", "Demo Equipment Officer"],
        "Username": ["user1", "admin", "elec", "hse", "maint", "equip"],
        "Role": ["User", "Administrator", "Responsible Person", "Responsible Person", "Responsible Person", "Responsible Person"],
        "Department": ["-", "-", "Facilities - Electrical", "Health & Safety Office", "Facilities & Maintenance", "Equipment Maintenance"]
    })

# ============================================
# 🔐 صفحة تسجيل الدخول
# ============================================
if not st.session_state.logged:
    st.markdown(f"""
    <div class="topbar">
        <div class="topbar-logo">
            UTAS
            <span>{t('org')}</span>
        </div>
        <div class="topbar-right">
            <button class="lang-btn" onclick="alert('Switch language')">🌐 {t('switch_lang')}</button>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br><br><br>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        with st.container(border=True):
            st.subheader(t('login'))
            user = st.text_input(t('username'), key="login_user")
            pwd = st.text_input(t('password'), type="password", key="login_pass")
            role = st.selectbox(t('role'), [t('role_user'), t('role_admin'), t('role_resp')], key="login_role")
            
            if st.button(t('login_btn'), use_container_width=True):
                if user and pwd:
                    st.session_state.logged = True
                    st.session_state.user = user
                    st.session_state.role = role
                    st.rerun()
                else:
                    st.error("⚠️ Please enter username and password")
            
            st.caption(t('demo'))
    
    with col2:
        st.markdown("<br><br>", unsafe_allow_html=True)
        st.markdown(f"""
        <div class="card" style="padding: 40px; text-align: center;">
            <h2 style="color: {NAVY};">🏛️ University of Technology<br>and Applied Sciences</h2>
            <p style="color: #666; font-size: 1.1rem;">📍 Salalah - Oman</p>
        </div>
        """, unsafe_allow_html=True)
    st.stop()

# ============================================
# 🏠 الشريط العلوي (بعد الدخول)
# ============================================
st.markdown(f"""
<div class="topbar">
    <div class="topbar-logo">
        UTAS
        <span>{t('org')}</span>
    </div>
    <div class="topbar-right">
        <button class="lang-btn {'active' if st.session_state.lang == 'en' else ''}">🟠 EN</button>
        <button class="lang-btn {'active' if st.session_state.lang == 'ar' else ''}">⚪ عربي</button>
        <span class="topbar-user">Demo {st.session_state.role} Officer</span>
        <button class="logout-btn">{t('logout')}</button>
    </div>
</div>
""", unsafe_allow_html=True)

# ============================================
# ⭐ نظام الأدوار
# ============================================
role = st.session_state.role

if role == t('role_admin'):
    pages_list = [t('reports'), t('users'), t('settings')]
elif role == t('role_resp'):
    pages_list = [t('assigned'), t('history')]
else:
    pages_list = [t('report_risk'), t('my_reports')]

# ============================================
# 📚 الشريط الجانبي
# ============================================
with st.sidebar:
    st.markdown("<br><br>", unsafe_allow_html=True)
    for p in pages_list:
        is_active = (p == pages_list[0])
        st.markdown(f'<div class="sidebar-item {"active" if is_active else ""}">{p}</div>', unsafe_allow_html=True)

# ============================================
# 📊 الصفحات
# ============================================
page = pages_list[0]  # الصفحة الأولى افتراضياً

# --- صفحة Report a Risk (User) ---
if page == t('report_risk'):
    st.markdown('<div class="main-content">', unsafe_allow_html=True)
    st.title(t('report_risk'))
    
    st.markdown("""
    <div style="border-left:5px solid #c62828; background:#fdecea; 
                padding:12px; border-radius:8px; color:#611a15; margin-bottom:20px;">
        ⚠️ If there is an immediate danger to life (fire, gas leak, electric shock), 
        call the emergency number / campus security FIRST. This form is not an emergency line.
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        with st.form("risk_form"):
            st.text_input(t('risk_title'))
            st.selectbox(t('risk_type'), ["Not sure - let the AI suggest", "Operational", "Cybersecurity", "Financial"])
            st.text_input(t('location'))
            
            c1, c2 = st.columns(2)
            with c1: st.date_input(t('date'), date.today())
            with c2: st.time_input("Time")
            
            st.text_area(t('description'), height=120)
            st.file_uploader("Attach Image (Optional)", type=["png", "jpg"])
            
            c1, c2 = st.columns(2)
            with c1: st.form_submit_button(t('submit'), use_container_width=True)
            with c2: st.form_submit_button(t('cancel'), use_container_width=True)
    
    with col2:
        st.markdown("### 📋 My Recent Reports")
        st.info("No reports match.")
    
    st.markdown(f'<div class="demo-banner">{t("demo_banner")}</div>', unsafe_allow_html=True)

# --- صفحة My Reports (User) ---
elif page == t('my_reports'):
    st.markdown('<div class="main-content">', unsafe_allow_html=True)
    st.title(t('my_reports'))
    reports = load_reports()
    st.dataframe(reports, use_container_width=True)

# --- صفحة Reports (Admin) ---
elif page == t('reports'):
    st.markdown('<div class="main-content">', unsafe_allow_html=True)
    st.title(t('reports'))
    reports = load_reports()
    
    c1, c2 = st.columns(2)
    with c1: st.selectbox("Status", ["All", "New", "Sent to Responsible", "In Progress", "Done", "Closed"])
    with c2: st.selectbox("Category", ["All", "Chemical Hazard", "Fire Hazard", "Electrical Hazard"])
    
    st.dataframe(reports, use_container_width=True)

# --- صفحة Users (Admin) ---
elif page == t('users'):
    st.markdown('<div class="main-content">', unsafe_allow_html=True)
    st.title(t('users'))
    users = load_users()
    st.dataframe(users, use_container_width=True)
    
    st.markdown("### Add user")
    with st.container(border=True):
        c1, c2 = st.columns(2)
        with c1: st.text_input("Full name")
        with c2: st.text_input("Username")
        c1, c2, c3 = st.columns(3)
        with c1: st.text_input("Password", type="password")
        with c2: st.selectbox("Role", ["User", "Administrator", "Responsible Person"])
        with c3: st.selectbox("Responsible Department", ["None", "Electrical", "HSE", "Maintenance", "Equipment"])
        st.button("Create")

# --- صفحة Settings (Admin) ---
elif page == t('settings'):
    st.markdown('<div class="main-content">', unsafe_allow_html=True)
    st.title(t('settings'))
    
    st.markdown("### AI model & training data")
    st.info("Only human-verified, real reports should be used for training.")
    
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Data", "synthetic")
    c2.metric("Rows", "1000")
    c3.metric("Macro-F1", "1.00")
    c4.metric("Classes", "59")
    
    st.warning("⚠️ Trained on SYNTHETIC sample data, not real incidents.")
    
    c1, c2 = st.columns(2)
    with c1: st.button("Train model on verified data")
    with c2: st.button("Re-train on synthetic dataset")

# --- صفحة Assigned Reports (Responsible) ---
elif page == t('assigned'):
    st.markdown('<div class="main-content">', unsafe_allow_html=True)
    st.title(t('assigned'))
    
    # التبويبات
    tab1, tab2, tab3 = st.tabs([t('new'), t('in_progress'), t('done')])
    
    reports = load_reports()
    
    with tab1:
        # New reports
        new_reports = reports[reports["Status"] == "Sent to Responsible"]
        if len(new_reports) > 0:
            st.dataframe(new_reports, use_container_width=True)
            st.markdown(f"Showing {len(new_reports)} reports")
            
            # تفاصيل التقرير المحدد
            st.markdown("### Assigned Report")
            with st.container(border=True):
                st.markdown(f"**ID:** {new_reports.iloc[0]['ID']}")
                st.markdown(f"**Risk Title:** {new_reports.iloc[0]['Title']}")
                st.markdown(f"**Risk Type:** {new_reports.iloc[0]['Risk Type']}")
                st.markdown(f"**Location:** {new_reports.iloc[0]['Location']}")
                st.markdown(f"**Date:** {new_reports.iloc[0]['Date']}")
                st.markdown(f"**Description:** {new_reports.iloc[0]['Description']}")
            
            # نموذج الرد
            st.markdown("### Your Response")
            with st.container(border=True):
                st.text_area(t('solution'), height=100)
                c1, c2, c3 = st.columns(3)
                with c1: st.radio(t('status'), [t('in_progress'), t('done')])
                with c2: st.date_input(t('exp_date'))
                with c3: st.file_uploader(t('evidence'), type=["png", "jpg"])
                st.button(t('send_admin'))
        else:
            st.info(t('no_reports'))
    
    with tab2:
        # In Progress reports
        progress_reports = reports[reports["Status"] == "In Progress"]
        if len(progress_reports) > 0:
            st.dataframe(progress_reports, use_container_width=True)
        else:
            st.info(t('no_reports'))
    
    with tab3:
        # Done reports (بدون نموذج رد)
        done_reports = reports[reports["Status"] == "Done"]
        if len(done_reports) > 0:
            st.dataframe(done_reports, use_container_width=True)
        else:
            st.info(t('no_reports'))
    
    st.markdown(f'<div class="demo-banner">{t("demo_banner")}</div>', unsafe_allow_html=True)

# --- صفحة History (Responsible) ---
elif page == t('history'):
    st.markdown('<div class="main-content">', unsafe_allow_html=True)
    st.title(t('history'))
    
    reports = load_reports()
    history_reports = reports[reports["Status"].isin(["Done", "Closed"])]
    
    st.dataframe(history_reports, use_container_width=True)
    st.markdown(f"Showing {len(history_reports)} reports")
    
    # تفاصيل التقرير
    if len(history_reports) > 0:
        st.markdown("### Assigned Report")
        with st.container(border=True):
            st.markdown(f"**ID:** {history_reports.iloc[0]['ID']}")
            st.markdown(f"**Risk Title:** {history_reports.iloc[0]['Title']}")
            st.markdown(f"**Risk Type:** {history_reports.iloc[0]['Risk Type']}")
            st.markdown(f"**Location:** {history_reports.iloc[0]['Location']}")
            st.markdown(f"**Date:** {history_reports.iloc[0]['Date']}")
            st.markdown(f"**Description:** {history_reports.iloc[0]['Description']}")
