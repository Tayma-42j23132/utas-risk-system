import streamlit as st
import pandas as pd
from datetime import date

# ============================================
# 🎨 إعدادات الصفحة والألوان
# ============================================
st.set_page_config(page_title="UTAS Risk Management", page_icon="🛡️", layout="wide")

NAVY = "#13317f"
ORANGE = "#f47b20"
BG = "#f7f9fc"

# ============================================
# 🌐 تهيئة اللغة
# ============================================
if "lang" not in st.session_state:
    st.session_state.lang = "en"
if "logged" not in st.session_state:
    st.session_state.logged = False

# ============================================
# 💄 CSS بسيط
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
    h1, h2, h3 {{ color: {NAVY}; }}
</style>
"""

st.markdown(get_css(), unsafe_allow_html=True)

# ============================================
# 🌐 قاموس الترجمة
# ============================================
TR = {
    "sys_name": {"en": "UTAS Risk Management System", "ar": "نظام إدارة المخاطر"},
    "org": {"en": "University of Technology and Applied Sciences - Salalah", "ar": "جامعة العلوم التطبيقية والتقنية - صلالة"},
    "welcome": {"en": "Welcome", "ar": "مرحباً"},
    "login": {"en": "🔐 Login", "ar": "🔐 تسجيل الدخول"},
    "user_email": {"en": "Username or Email", "ar": "اسم المستخدم أو البريد"},
    "password": {"en": "Password", "ar": "كلمة المرور"},
    "role": {"en": "Role", "ar": "الصلاحية"},
    "role_user": {"en": "User", "ar": "مستخدم"},
    "role_admin": {"en": "Administrator", "ar": "مدير نظام"},
    "role_resp": {"en": "Responsible Person", "ar": "شخص مسؤول"},
    "login_btn": {"en": "Login", "ar": "دخول"},
    "forgot": {"en": "Forgot password?", "ar": "نسيت كلمة المرور؟"},
    "dashboard": {"en": "📊 Dashboard", "ar": "📊 لوحة التحكم"},
    "report_risk": {"en": "⚠️ Report a Risk", "ar": "⚠️ إبلاغ عن خطر"},
    "my_reports": {"en": "📋 My Reports", "ar": "📋 تقاريري"},
    "assigned": {"en": "📥 Assigned Reports", "ar": "📥 التقارير المُسندة"},
    "users": {"en": "👥 Users", "ar": "👥 المستخدمون"},
    "history": {"en": "📜 History", "ar": "📜 السجل"},
    "settings": {"en": "⚙️ Settings", "ar": "⚙️ الإعدادات"},
    "logout": {"en": "🚪 Logout", "ar": "🚪 تسجيل الخروج"},
    "total_reports": {"en": "Total Reports", "ar": "إجمالي التقارير"},
    "new": {"en": "New", "ar": "جديد"},
    "in_progress": {"en": "In Progress", "ar": "قيد المعالجة"},
    "resolved": {"en": "Resolved", "ar": "تم الحل"},
    "risk_title": {"en": "Risk Title", "ar": "عنوان الخطر"},
    "risk_type": {"en": "Risk Type", "ar": "نوع الخطر"},
    "location": {"en": "Location / Department", "ar": "الموقع / القسم"},
    "date": {"en": "Date", "ar": "التاريخ"},
    "description": {"en": "Description", "ar": "الوصف"},
    "submit": {"en": "✅ Submit", "ar": "✅ إرسال"},
    "cancel": {"en": "❌ Cancel", "ar": "❌ إلغاء"},
    "success": {"en": "✅ Submitted successfully!", "ar": "✅ تم الإرسال بنجاح!"},
}

def t(key):
    return TR.get(key, {}).get(st.session_state.lang, key)

def toggle_lang():
    st.session_state.lang = "ar" if st.session_state.lang == "en" else "en"
    st.rerun()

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
# 🔐 صفحة تسجيل الدخول
# ============================================
if not st.session_state.logged:
    lang_col1, lang_col2 = st.columns([5, 1])
    with lang_col2:
        btn_text = "العربية" if st.session_state.lang == "en" else "English"
        if st.button(f"🌐 {btn_text}", use_container_width=True):
            toggle_lang()
    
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
            user = st.text_input(t('user_email'))
            pwd = st.text_input(t('password'), type="password")
            role = st.selectbox(t('role'), [t('role_user'), t('role_admin'), t('role_resp')])
            
            if st.button(t('login_btn'), use_container_width=True):
                if user and pwd:
                    st.session_state.logged = True
                    st.session_state.user = user
                    st.session_state.role = role
                    st.rerun()
                else:
                    st.error("⚠️ Please enter username and password")
            
            st.caption("💡 Demo: admin / admin123")
    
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
# 🏠 الشريط العلوي
# ============================================
lang_col1, lang_col2 = st.columns([4, 1])
with lang_col2:
    btn_text = "العربية" if st.session_state.lang == "en" else "English"
    if st.button(f"🌐 {btn_text}", use_container_width=True):
        toggle_lang()

st.markdown(f"""
<div class="header">
    <div style="display: flex; justify-content: space-between; align-items: center;">
        <div>
            <h1 style="font-size: 1.5rem;">🛡️ UTAS RMS</h1>
            <p style="margin: 0;">{t('welcome')}, {st.session_state.user} 👋</p>
        </div>
        <div style="font-size: 1.5rem;">🔔</div>
    </div>
</div>
""", unsafe_allow_html=True)

# ============================================
# 📚 الشريط الجانبي
# ============================================
with st.sidebar:
    st.markdown(f"### 🛡️ UTAS System")
    st.markdown("---")
    page = st.radio(
        "Menu",
        [t('dashboard'), t('report_risk'), t('my_reports'), 
         t('assigned'), t('users'), t('history'), t('settings')],
        label_visibility="collapsed"
    )
    st.markdown("---")
    if st.button(t('logout'), use_container_width=True):
        st.session_state.logged = False
        st.rerun()

# ============================================
# 📊 لوحة التحكم
# ============================================
if page == t('dashboard'):
    st.title(t('dashboard'))
    
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(f'<div class="card"><h3>{t("total_reports")}</h3><h1>128</h1></div>', unsafe_allow_html=True)
    with c2:
        st.markdown(f'<div class="card"><h3>{t("new")}</h3><h1 style="color: #3B82F6">12</h1></div>', unsafe_allow_html=True)
    with c3:
        st.markdown(f'<div class="card"><h3>{t("in_progress")}</h3><h1 style="color: #F59E0B">34</h1></div>', unsafe_allow_html=True)
    with c4:
        st.markdown(f'<div class="card"><h3>{t("resolved")}</h3><h1 style="color: #27AE60">82</h1></div>', unsafe_allow_html=True)
    
    st.markdown("---")
    st.subheader("📋 Recent Reports")
    st.dataframe(reports, use_container_width=True, hide_index=True)

# ============================================
# ⚠️ إبلاغ عن خطر
# ============================================
elif page == t('report_risk'):
    st.title(t('report_risk'))
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        with st.form("risk_form"):
            st.text_input(t('risk_title'))
            st.selectbox(t('risk_type'), ["Operational", "Cybersecurity", "Financial", "Academic", "Compliance", "Reputational"])
            st.text_input(t('location'))
            st.date_input(t('date'), date.today())
            st.text_area(t('description'), height=120)
            st.file_uploader("Attach Image (Optional)", type=["png", "jpg"])
            
            c1, c2 = st.columns(2)
            with c1:
                submitted = st.form_submit_button(t('submit'), use_container_width=True)
            with c2:
                st.form_submit_button(t('cancel'), use_container_width=True)
            
            if submitted:
                st.success(t('success'))
    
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
# 📋 تقاريري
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
# 📥 التقارير المُسندة
# ============================================
elif page == t('assigned'):
    st.title(t('assigned'))
    
    tab1, tab2, tab3 = st.tabs(["🆕 New", "⏳ In Progress", "✅ Done"])
    
    with tab2:
        st.markdown("### 📄 RPT-2025-0042: Water leak in Lab 2")
        st.markdown("- **Type:** Operational")
        st.markdown("- **Location:** Main Building, Lab 2")
        st.markdown("- **Admin Note:** Please investigate and update.")
        
        st.markdown("---")
        st.markdown("### ✍️ Your Response")
        st.text_area("Solution / Actions Taken", height=100)
        st.radio("Status", ["In Progress", "Done"], horizontal=True)
        st.date_input("Expected Completion Date")
        st.file_uploader("Attach Evidence (Optional)", type=["png", "jpg"])
        
        if st.button("📤 Send to Admin", use_container_width=True):
            st.success("✅ Sent to administrator!")

# ============================================
# 👥 المستخدمون
# ============================================
elif page == t('users'):
    st.title(t('users'))
    
    users = pd.DataFrame({
        "Name": ["Salim Al Harthi", "Fatima Al Riyami", "Khalid Al Saadi", "Nasser Al Riwahi"],
        "Email": ["salim@utas.edu.om", "fatima@utas.edu.om", "khalid@utas.edu.om", "nasser@utas.edu.om"],
        "Role": ["Administrator", "User", "Responsible Person", "User"],
        "Department": ["IT", "Academic", "Finance", "Library"],
        "Status": ["Active", "Active", "Active", "Inactive"]
    })
    
    c1, c2, c3 = st.columns(3)
    c1.metric("Total Users", "45")
    c2.metric("Active", "38")
    c3.metric("Inactive", "7")
    
    st.markdown("---")
    st.dataframe(users, use_container_width=True, hide_index=True)
    st.button("➕ Add User", use_container_width=True)

# ============================================
# 📜 السجل
# ============================================
elif page == t('history'):
    st.title(t('history'))
    
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Events", "1,245")
    c2.metric("Today", "34")
    c3.metric("Hourly", "12")
    c4.metric("Active Users", "48")
    
    st.markdown("---")
    
    history = pd.DataFrame({
        "Date": ["2024/05/20", "2024/05/19", "2024/05/18", "2024/05/17", "2024/05/16"],
        "ID": ["R-1024", "R-1023", "R-1022", "R-1021", "R-1020"],
        "User": ["Salim", "Fatima", "Admin", "Fatima", "Fatima"],
        "Description": ["Updated risk status", "Added attachment", "Assigned responsible", "Reviewed report", "Created report"]
    })
    
    st.dataframe(history, use_container_width=True, hide_index=True)

# ============================================
# ⚙️ الإعدادات
# ============================================
elif page == t('settings'):
    st.title(t('settings'))
    
    st.subheader("👤 Profile")
    col1, col2 = st.columns([1, 2])
    with col1:
        st.markdown("📷 Photo")
        st.file_uploader("", type=["png", "jpg"], label_visibility="collapsed")
    with col2:
        st.text_input("Full Name", "Ahmed Al Balushi")
        st.text_input("Employee ID", "UTAS-84729")
        st.text_input("Email", "ahmed@utas.edu.om")
        st.selectbox("Department", ["Engineering", "IT", "Academic"])
    
    st.button("💾 Save Changes", use_container_width=True)
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("🌐 Language")
        st.radio("", ["English", "العربية"], horizontal=True)
        
        st.subheader("🔔 Notifications")
        st.toggle("Email on new report", value=True)
        st.toggle("Email on status change", value=True)
        st.toggle("Weekly summary", value=False)
    
    with col2:
        st.subheader("🔒 Security")
        st.text_input("Current Password", type="password")
        st.text_input("New Password", type="password")
        st.text_input("Confirm Password", type="password")
        st.button("🔑 Update Password", use_container_width=True)
