import streamlit as st
import pandas as pd
from datetime import date

# ============================================
# 🎨 إعدادات الصفحة
# ============================================
st.set_page_config(page_title="UTAS Risk Management", page_icon="🛡️", layout="wide")

# ألوان UTAS الرسمية
NAVY = "#13317f"
ORANGE = "#f47b20"
BG = "#f3f6fb"

# ============================================
# 🌐 تهيئة اللغة والدخول
# ============================================
if "lang" not in st.session_state:
    st.session_state.lang = "en"
if "logged" not in st.session_state:
    st.session_state.logged = False

# ============================================
# 📚 قاموس الترجمة (مختصر)
# ============================================
T = {
    "sys_name": {"en": "UTAS Risk Management System", "ar": "نظام إدارة المخاطر"},
    "org": {"en": "University of Technology and Applied Sciences - Salalah", "ar": "جامعة العلوم التطبيقية والتقنية - صلالة"},
    "login": {"en": "Login", "ar": "تسجيل الدخول"},
    "username": {"en": "Username or Email", "ar": "اسم المستخدم أو البريد"},
    "password": {"en": "Password", "ar": "كلمة المرور"},
    "role": {"en": "Role", "ar": "الصلاحية"},
    "login_btn": {"en": "Login", "ar": "دخول"},
    "demo": {"en": "💡 Demo: user1/user123 · admin/admin123 · elec/resp123", "ar": "💡 للتجربة: user1/user123 · admin/admin123 · elec/resp123"},
    "welcome": {"en": "Welcome", "ar": "مرحباً"},
    "dashboard": {"en": "📊 Dashboard", "ar": "📊 لوحة التحكم"},
    "report": {"en": "⚠️ Report a Risk", "ar": "⚠️ إبلاغ عن خطر"},
    "my_reports": {"en": "📋 My Reports", "ar": "📋 تقاريري"},
    "reports": {"en": "📋 Reports", "ar": "📋 التقارير"},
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
    "role_user": {"en": "User", "ar": "مستخدم"},
    "role_admin": {"en": "Administrator", "ar": "مدير نظام"},
    "role_resp": {"en": "Responsible Person", "ar": "شخص مسؤول"},
    "campus_map": {"en": "🗺️ Location on campus (optional)", "ar": "🗺️ الموقع في الحرم (اختياري)"},
    "map_hint": {"en": "Click a numbered building on the map, or choose from the list.", "ar": "اضغط على مبنى مرقّم في الخريطة أو اختر من القائمة."},
    "additional": {"en": "Additional details (helps the AI)", "ar": "تفاصيل إضافية (تساعد الذكاء الاصطناعي)"},
    "floor": {"en": "Floor", "ar": "الطابق"},
    "people": {"en": "People exposed", "ar": "عدد الأشخاص المعرضين"},
    "urgency": {"en": "Urgency", "ar": "الاستعجال"},
}

def t(key):
    return T.get(key, {}).get(st.session_state.lang, key)

# ============================================
# 💄 CSS مبسّط (مع إصلاح لون اللغة)
# ============================================
def get_css():
    rtl = "rtl" if st.session_state.lang == "ar" else "ltr"
    return f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;700&display=swap');
    * {{ font-family: 'Cairo', sans-serif; }}
    html, body, [data-testid="stAppViewContainer"] {{ direction: {rtl}; }}
    [data-testid="stAppViewContainer"] {{ background: {BG}; }}
    
    /* الشريط العلوي */
    .header {{
        background: {NAVY}; color: white; padding: 18px 30px;
        border-radius: 12px; margin-bottom: 20px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }}
    .header h1 {{ color: white; margin: 0; font-size: 1.5rem; }}
    .header p {{ margin: 5px 0 0; opacity: 0.9; font-size: 0.9rem; }}
    
    /* بطاقات الإحصائيات */
    .card {{
        background: white; padding: 20px; border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        border-bottom: 4px solid {ORANGE};
        text-align: center;
    }}
    .card h3 {{ color: #666; font-size: 0.9rem; margin: 0; }}
    .card h1 {{ color: {NAVY}; font-size: 2.2rem; margin: 10px 0 0; }}
    
    /* الأزرار برتقالية */
    .stButton > button, .stFormSubmitButton > button {{
        background: {ORANGE}; color: white; border: none;
        border-radius: 8px; font-weight: 600;
    }}
    
    /* ⭐ إصلاح: لون خط اللغة أسود واضح */
    .stSelectbox label, .stSelectbox div[data-baseweb="select"] {{
        color: #000 !important;
    }}
    .stSelectbox div[data-baseweb="select"] > div {{
        color: #000 !important;
        font-weight: 600;
    }}
    
    /* شارات الحالة */
    .chip {{
        display: inline-block; padding: 4px 14px;
        border-radius: 20px; font-weight: 600; font-size: 0.82rem;
        color: white;
    }}
    
    /* تنبيه الطوارئ */
    .alert {{
        border-left: 5px solid #c62828; background: #fdecea;
        padding: 12px 16px; border-radius: 8px;
        color: #611a15; margin-bottom: 15px;
    }}
    
    /* الخريطة */
    .map-box {{
        background: white; padding: 15px; border-radius: 12px;
        border: 2px solid {NAVY}; text-align: center;
    }}
    .map-label {{
        background: {ORANGE}; color: white; padding: 8px 16px;
        border-radius: 8px; display: inline-block; margin-top: 10px;
        font-weight: 700;
    }}
    
    h1, h2, h3 {{ color: {NAVY}; }}
</style>
"""

st.markdown(get_css(), unsafe_allow_html=True)

# ============================================
# 🗺️ قائمة مباني UTAS (بديل الخريطة التفاعلية)
# ============================================
BUILDINGS = {
    "1": "Main Building",
    "2": "Business Studies (BUSS)",
    "3": "Administration & Finance (Bldg. #1)",
    "4": "Student's Outside Parking",
    "5": "Staff Parking Area",
    "6": "Library",
    "7": "Chemical & Petroleum Lab",
    "8": "Civil & Architecture Engineering (CIVL)",
    "9": "Mechanical Workshop",
    "10": "Electrical Workshop",
    "11": "Career Guidance Building",
    "12": "Multi-Purpose Building",
    "13": "Information Technology Building (I.T.)",
    "14": "Sports Complex",
    "15": "Cafeteria",
}

# ============================================
# 📊 بيانات تجريبية
# ============================================
reports = pd.DataFrame({
    "ID": ["RPT-001", "RPT-002", "RPT-003", "RPT-004", "RPT-005"],
    "Title": ["Water leak in Lab 2", "Suspicious login", "Budget overspend", "Low attendance", "Outdated software"],
    "Type": ["Operational", "Cybersecurity", "Financial", "Operational", "Compliance"],
    "Location": ["Lab 2", "Online Portal", "Workshops", "Training Center", "IT Dept"],
    "Reporter": ["Salim", "Fatima", "Khalid", "Nasrym", "Nasser"],
    "Date": ["12 May 2024", "13 May 2024", "14 May 2024", "15 May 2024", "16 May 2024"],
    "Status": ["New", "Sent", "In Progress", "Done", "Closed"]
})

# ============================================
# 🔐 صفحة تسجيل الدخول (مع الدور)
# ============================================
if not st.session_state.logged:
    # زر تبديل اللغة في الأعلى
    lang_col1, lang_col2 = st.columns([5, 1])
    with lang_col2:
        lang_text = "العربية" if st.session_state.lang == "en" else "English"
        if st.button(f"🌐 {lang_text}", use_container_width=True):
            st.session_state.lang = "ar" if st.session_state.lang == "en" else "en"
            st.rerun()
    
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
            user = st.text_input(t('username'), key="login_user")
            pwd = st.text_input(t('password'), type="password", key="login_pass")
            
            # ⭐ الدور في صفحة اللوجين
            role = st.selectbox(t('role'), 
                [t('role_user'), t('role_admin'), t('role_resp')], 
                key="login_role")
            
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
    lang_text = "العربية" if st.session_state.lang == "en" else "English"
    if st.button(f"🌐 {lang_text}", use_container_width=True):
        st.session_state.lang = "ar" if st.session_state.lang == "en" else "en"
        st.rerun()

st.markdown(f"""
<div class="header">
    <div style="display: flex; justify-content: space-between; align-items: center;">
        <div>
            <h1>🛡️ UTAS RMS</h1>
            <p>{t('welcome')}, {st.session_state.user} 👋 ({st.session_state.role})</p>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ============================================
# ⭐ نظام الأدوار - كل دور يرى صفحاته فقط
# ============================================
role = st.session_state.role

if role == t('role_admin'):
    pages_list = [t('reports'), t('users'), t('settings')]
elif role == t('role_resp'):
    pages_list = [t('assigned'), t('history')]
else:
    pages_list = [t('dashboard'), t('report'), t('my_reports')]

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
# 📊 لوحة التحكم (للمستخدم)
# ============================================
if page == t('dashboard'):
    st.title(t('dashboard'))
    
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(f'<div class="card"><h3>{t("total")}</h3><h1>128</h1></div>', unsafe_allow_html=True)
    with c2:
        st.markdown(f'<div class="card"><h3>{t("new")}</h3><h1 style="color: #3B82F6">12</h1></div>', unsafe_allow_html=True)
    with c3:
        st.markdown(f'<div class="card"><h3>{t("progress")}</h3><h1 style="color: #F59E0B">34</h1></div>', unsafe_allow_html=True)
    with c4:
        st.markdown(f'<div class="card"><h3>{t("resolved")}</h3><h1 style="color: #27AE60">82</h1></div>', unsafe_allow_html=True)
    
    st.markdown("---")
    st.subheader("📋 Recent Reports")
    st.dataframe(reports, use_container_width=True, hide_index=True)

# ============================================
# ⚠️ إبلاغ عن خطر (مع الخريطة المبسطة)
# ============================================
elif page == t('report'):
    st.title(t('report'))
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # تنبيه الطوارئ
        st.markdown("""
        <div class="alert">
            ⚠️ If there is an immediate danger to life (fire, gas leak, electric shock), 
            call the emergency number / campus security FIRST. This form is not an emergency line.
        </div>
        """, unsafe_allow_html=True)
        
        with st.form("risk_form"):
            # 🗺️ الخريطة المبسطة
            st.markdown(f"**{t('campus_map')}**")
            st.caption(t('map_hint'))
            
            # عرض صورة الخريطة (إذا موجودة)
            try:
                st.image("assets/campus_map.png", use_container_width=True)
            except:
                st.info("📷 Place campus_map.png in assets/ folder")
            
            # اختيار المبنى من القائمة
            building_options = ["Not specified"] + [f"{k} - {v}" for k, v in BUILDINGS.items()]
            selected_building = st.selectbox("Or choose from the list", building_options)
            
            # عرض اسم المبنى المختار
            if selected_building != "Not specified":
                st.markdown(f'<div class="map-label">📍 {selected_building}</div>', unsafe_allow_html=True)
            
            st.text_input(t('risk_title'))
            st.selectbox(t('risk_type'), 
                ["Not sure - let the AI suggest", "Operational", "Cybersecurity", 
                 "Financial", "Academic", "Compliance", "Reputational"])
            st.text_input(t('location') + " (room/dept)")
            
            c1, c2 = st.columns(2)
            with c1:
                st.date_input(t('date'), date.today())
            with c2:
                st.time_input("Time")
            
            st.text_area(t('description'), height=120)
            st.caption("Do not write names or personal identifiers in the description.")
            st.file_uploader("Attach Image (Optional)", type=["png", "jpg"])
            
            # تفاصيل إضافية (تساعد AI)
            with st.expander(t('additional')):
                c1, c2 = st.columns(2)
                with c1:
                    st.selectbox(t('floor'), ["Ground", "1", "2", "3"])
                    st.selectbox(t('people'), ["Unknown", "1-5", "6-20", "21-50", "50+"])
                    st.selectbox("Has anyone been injured?", ["No", "Yes", "Unknown"])
                    st.selectbox("Are there existing protective measures?", ["Unknown", "Yes", "No"])
                    st.selectbox("Likelihood (reporter's estimate)", ["Not sure", "1", "2", "3", "4", "5"])
                with c2:
                    st.selectbox("Location type", ["Lab", "Office", "Corridor", "Workshop", "Other"])
                    st.selectbox("How often are people exposed?", ["Unknown", "Rarely", "Sometimes", "Often"])
                    st.selectbox("Is the hazard still active now?", ["No", "Yes", "Unknown"])
                    st.selectbox("Is there visible damage?", ["Unknown", "Yes", "No"])
                    st.selectbox("Severity (reporter's estimate)", ["Not sure", "1", "2", "3", "4", "5"])
                st.selectbox(t('urgency'), ["Normal", "High", "Immediate"], index=0)
            
            c1, c2 = st.columns(2)
            with c1:
                submitted = st.form_submit_button(t('submit'), use_container_width=True)
            with c2:
                st.form_submit_button(t('cancel'), use_container_width=True)
            
            if submitted:
                st.success(t('success'))
                st.info("📌 Keep your tracking code: **RPT-2026-0001**")
    
    with col2:
        st.markdown("### 📋 My Recent Reports")
        st.markdown("""
        <div class="card" style="border-bottom-color: #3B82F6;">
            <b>Water leak in Lab 2</b><br>
            <span class="chip" style="background: #3B82F6;">New</span>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("""
        <div class="card" style="border-bottom-color: #27AE60;">
            <b>Suspicious login</b><br>
            <span class="chip" style="background: #27AE60;">Done</span>
        </div>
        """, unsafe_allow_html=True)

# ============================================
# 📋 تقاريري (للمستخدم)
# ============================================
elif page == t('my_reports'):
    st.title(t('my_reports'))
    
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total", "42")
    c2.metric("Open", "15")
    c3.metric("In Progress", "18")
    c4.metric("Closed", "9")
    
    st.markdown("---")
    st.dataframe(reports, use_container_width=True, hide_index=True)

# ============================================
# 📋 التقارير (للمدير)
# ============================================
elif page == t('reports'):
    st.title(t('reports'))
    
    # فلاتر
    c1, c2 = st.columns(2)
    with c1:
        filter_status = st.selectbox("Status", ["All", "New", "Sent to Responsible", "In Progress", "Done", "Closed", "Returned"])
    with c2:
        filter_type = st.selectbox("Category", ["All", "Fire Hazard", "Electrical Hazard", "Chemical Hazard", "Physical Hazard", "Equipment Damage"])
    
    st.dataframe(reports, use_container_width=True, hide_index=True)
    st.caption(f"Showing {len(reports)} reports")

# ============================================
# 👥 المستخدمون (للمدير)
# ============================================
elif page == t('users'):
    st.title(t('users'))
    
    users = pd.DataFrame({
        "Name": ["Ahmed Al Balushi", "Demo Admin", "Demo Electrical Officer", "Demo HSE Officer", "Demo Maintenance Officer", "Demo Equipment Officer"],
        "Username": ["user1", "admin", "elec", "hse", "maint", "equip"],
        "Role": ["User", "Administrator", "Responsible Person", "Responsible Person", "Responsible Person", "Responsible Person"],
        "Responsible Department": ["-", "-", "Facilities - Electrical", "Health & Safety Office", "Facilities & Maintenance", "Equipment Maintenance"]
    })
    
    st.dataframe(users, use_container_width=True, hide_index=True)
    st.button("Delete selected user")
    
    st.markdown("---")
    st.subheader("Add user")
    
    with st.form("add_user_form"):
        c1, c2 = st.columns(2)
        with c1:
            st.text_input("Full name")
            st.text_input("Password", type="password")
        with c2:
            st.text_input("Username")
            c3, c4 = st.columns(2)
            with c3:
                st.selectbox("Role", ["User", "Administrator", "Responsible Person"])
            with c4:
                st.selectbox("Responsible Department", ["None", "Facilities - Electrical", "Health & Safety Office", "Facilities & Maintenance", "Equipment Maintenance"])
        
        st.form_submit_button("Create", type="primary")

# ============================================
# ⚙️ الإعدادات (للمدير)
# ============================================
elif page == t('settings'):
    st.title(t('settings'))
    
    with st.container(border=True):
        st.subheader("AI model & training data")
        st.info("Only human-verified, real reports should be used for training. Demo rows are excluded by default.")
        
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Data", "synthetic")
        c2.metric("Rows", "1000")
        c3.metric("Macro-F1 (hold-out)", "1.00")
        c4.metric("Classes", "59")
        
        st.caption("TF-IDF(word+char) + LogisticRegression · 2026-11-20")
        st.warning("⚠️ Trained on SYNTHETIC sample data. Scores prove the pipeline only; do not quote them as real accuracy.")
        
        st.checkbox("Include demo rows (for testing the pipeline only)")
        st.metric("Verified rows", "0")
        
        c1, c2 = st.columns(2)
        with c1:
            st.button("Download Excel")
            st.button("Train model on verified data")
        with c2:
            st.button("Re-train on the synthetic sample dataset")

# ============================================
# 📥 التقارير المُسندة (للمسؤول)
# ============================================
elif page == t('assigned'):
    st.title(t('assigned'))
    
    tab1, tab2, tab3 = st.tabs(["New", "In Progress", "Done"])
    
    with tab1:
        st.dataframe(reports[reports["Status"] == "Sent"], use_container_width=True, hide_index=True)
        
        st.markdown("---")
        st.subheader("Assigned Report")
        st.markdown("**ID:** RPT-DEMO-018")
        st.markdown("**Risk Title:** أسلاك مكشوفة خلف السبورة في القاعة")
        st.markdown("**Risk Type:** Electrical Hazard")
        st.markdown("**Location:** Information Technology Building (I.T.)")
        st.markdown("**Date:** 12 Dec 2026")
        st.markdown("**Description:** أسلاك مكشوفة خلف السبورة في القاعة.")
        
        st.subheader("Your Response")
        st.text_area("Solution / Actions Taken", height=100)
        c1, c2, c3 = st.columns(3)
        with c1:
            st.radio("Status", ["In Progress", "Done"], horizontal=True)
        with c2:
            st.date_input("Expected Completion Date")
        with c3:
            st.file_uploader("Attach Evidence (Optional)", type=["png", "jpg"])
        
        st.button("Send to Admin", type="primary")
    
    with tab2:
        st.info("No reports in progress.")
    
    with tab3:
        st.info("No completed reports.")

# ============================================
# 📜 السجل (للمسؤول)
# ============================================
elif page == t('history'):
    st.title(t('history'))
    
    history = pd.DataFrame({
        "ID": ["RPT-DEMO-015", "RPT-DEMO-008", "RPT-DEMO-017", "RPT-DEMO-011"],
        "Title": ["Strong fumes in the lab", "Emergency exit blocked", "انسكاب مادة كيميائية في المختبر", "Gas smell near the lab storage room"],
        "Risk Type": ["Chemical Hazard", "Fire Hazard", "Chemical Hazard", "Fire Hazard"],
        "Location": ["Business Studies Building", "Multi-Purpose Building", "Administration & Finance", "Career Guidance Building"],
        "Reported By": ["Visitor", "Visitor", "Visitor", "Visitor"],
        "Date": ["19 Dec 2026", "28 Nov 2026", "25 Nov 2026", "13 Nov 2026"],
        "Status": ["Done", "Done", "Closed", "Done"]
    })
    
    st.dataframe(history, use_container_width=True, hide_index=True)
    st.caption("Showing 4 reports")
