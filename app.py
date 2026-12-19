import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date

# ============================================
# 🎨 نفس الألوان والتصميم (لم يتغير شيء)
# ============================================
PRIMARY = "#0D7377"
SECONDARY = "#FFC107"
DARK = "#1A1A2E"
LIGHT = "#F0F4F8"

# ============================================
# 🌐 تهيئة اللغة
# ============================================
if "lang" not in st.session_state:
    st.session_state.lang = "ar"

# ============================================
# 💄 CSS (نفس التصميم + إضافة دعم RTL)
# ============================================
def get_css():
    lang = st.session_state.lang
    direction = "rtl" if lang == "ar" else "ltr"
    return f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Tajawal:wght@400;700&display=swap');
    * {{ font-family: 'Tajawal', sans-serif; }}
    html, body, [data-testid="stAppViewContainer"] {{ direction: {direction}; }}
    
    [data-testid="stAppViewContainer"] {{
        background: linear-gradient(135deg, #F0F4F8 0%, #E8EEF7 100%);
    }}
    
    .header {{
        background: linear-gradient(90deg, {DARK} 0%, {PRIMARY} 100%);
        color: white;
        padding: 20px 30px;
        border-radius: 15px;
        box-shadow: 0 8px 20px rgba(0,0,0,0.15);
        margin-bottom: 25px;
    }}
    .header h1 {{ color: white; margin: 0; font-size: 1.8rem; }}
    .header span {{ font-size: 0.9rem; opacity: 0.9; }}
    
    .stat-card {{
        background: white;
        padding: 25px;
        border-radius: 15px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.08);
        text-align: center;
        border-bottom: 5px solid {PRIMARY};
        transition: transform 0.3s;
    }}
    .stat-card:hover {{ transform: translateY(-5px); }}
    .stat-card h3 {{ color: #666; font-size: 0.9rem; margin-bottom: 10px; }}
    .stat-card h1 {{ color: {PRIMARY}; font-size: 2.5rem; margin: 0; }}
    
    .stButton > button {{
        background: linear-gradient(90deg, {PRIMARY}, #14A085);
        color: white;
        border: none;
        border-radius: 25px;
        font-weight: 700;
        padding: 12px 30px;
        box-shadow: 0 4px 10px rgba(13,115,119,0.3);
    }}
    .stButton > button:hover {{
        background: linear-gradient(90deg, #14A085, {PRIMARY});
        transform: scale(1.05);
    }}
    
    .badge {{
        display: inline-block;
        padding: 6px 18px;
        border-radius: 25px;
        font-weight: 700;
        font-size: 0.85rem;
        color: white;
    }}
    .badge-new {{ background: linear-gradient(90deg, #3B82F6, #60A5FA); }}
    .badge-progress {{ background: linear-gradient(90deg, #F59E0B, #FBBF24); }}
    .badge-done {{ background: linear-gradient(90deg, #10B981, #34D399); }}
    .badge-closed {{ background: linear-gradient(90deg, #6B7280, #95A5A6); }}
    .badge-sent {{ background: linear-gradient(90deg, #8B5CF6, #A78BFA); }}
    
    h1, h2, h3 {{ color: {DARK}; }}
    
    /* راديو اللغة - نقاط ملونة */
    .st-key-lang_radio [data-testid="stRadio"] {{
        display: flex;
        gap: 15px;
        justify-content: center;
    }}
    .st-key-lang_radio [data-testid="stRadio"] label {{
        display: flex;
        align-items: center;
        gap: 6px;
        cursor: pointer;
        color: white !important;
        font-weight: 600;
    }}
</style>
"""

st.set_page_config(page_title="UTAS Risk Management", page_icon="🛡️", layout="wide")
st.markdown(get_css(), unsafe_allow_html=True)

# ============================================
# 🌐 قاموس الترجمة (بسيط وواضح)
# ============================================
TR = {
    # الشريط العلوي
    "sys_name": {"en": "UTAS Risk Management System", "ar": "نظام إدارة المخاطر"},
    "org": {"en": "University of Technology and Applied Sciences - Salalah", 
            "ar": "جامعة العلوم التطبيقية والتقنية - صلالة"},
    "welcome": {"en": "Welcome", "ar": "مرحباً"},
    
    # تسجيل الدخول
    "login": {"en": "🔐 Login", "ar": "🔐 تسجيل الدخول"},
    "user_email": {"en": "Username or Email", "ar": "اسم المستخدم أو البريد الإلكتروني"},
    "password": {"en": "Password", "ar": "كلمة المرور"},
    "role": {"en": "Role", "ar": "الصلاحية"},
    "role_user": {"en": "User", "ar": "مستخدم"},
    "role_admin": {"en": "Administrator", "ar": "مدير نظام"},
    "role_resp": {"en": "Responsible Person", "ar": "شخص مسؤول"},
    "login_btn": {"en": "Login", "ar": "دخول"},
    "forgot": {"en": "Forgot password?", "ar": "نسيت كلمة المرور؟"},
    "bad_login": {"en": "Please enter username and password", 
                  "ar": "الرجاء إدخال اسم المستخدم وكلمة المرور"},
    "demo_hint": {"en": "💡 Demo: admin / admin123", "ar": "💡 للتجربة: admin / admin123"},
    "uni_name": {"en": "University of Technology and Applied Sciences", 
                 "ar": "جامعة العلوم التطبيقية والتقنية"},
    "location": {"en": "📍 Salalah - Sultanate of Oman", "ar": "📍 صلالة - سلطنة عُمان"},
    
    # القائمة
    "menu": {"en": "Menu", "ar": "القائمة"},
    "dashboard": {"en": "📊 Dashboard", "ar": "📊 لوحة التحكم"},
    "report_risk": {"en": "⚠️ Report a Risk", "ar": "⚠️ إبلاغ عن خطر"},
    "my_reports": {"en": "📋 My Reports", "ar": "📋 تقاريري"},
    "assigned": {"en": "📥 Assigned Reports", "ar": "📥 التقارير المُسندة"},
    "users": {"en": "👥 Users", "ar": "👥 المستخدمون"},
    "history": {"en": "📜 History", "ar": "📜 السجل"},
    "settings": {"en": "⚙️ Settings", "ar": "⚙️ الإعدادات"},
    "logout": {"en": "🚪 Logout", "ar": "🚪 تسجيل الخروج"},
    
    # لوحة التحكم
    "total_reports": {"en": "Total Reports", "ar": "إجمالي التقارير"},
    "new": {"en": "New", "ar": "جديد"},
    "in_progress": {"en": "In Progress", "ar": "قيد المعالجة"},
    "resolved": {"en": "Resolved", "ar": "تم الحل"},
    "risk_distribution": {"en": "📈 Risk Distribution by Type", "ar": "📈 توزيع المخاطر حسب النوع"},
    "monthly_trend": {"en": "📉 Monthly Trend", "ar": "📉 الاتجاه الشهري"},
    "recent_reports": {"en": "📋 Recent Reports", "ar": "📋 آخر التقارير"},
    
    # إبلاغ
    "risk_title": {"en": "Risk Title", "ar": "عنوان الخطر"},
    "risk_type": {"en": "Risk Type", "ar": "نوع الخطر"},
    "location_dept": {"en": "Location / Department", "ar": "الموقع / القسم"},
    "date_time": {"en": "Date and Time", "ar": "التاريخ"},
    "risk_desc": {"en": "Risk Description", "ar": "وصف الخطر"},
    "attach_img": {"en": "Attach Image (Optional)", "ar": "إرفاق صورة (اختياري)"},
    "submit": {"en": "✅ Submit Report", "ar": "✅ إرسال التقرير"},
    "cancel": {"en": "❌ Cancel", "ar": "❌ إلغاء"},
    "success": {"en": "✅ Report submitted successfully!", "ar": "✅ تم إرسال التقرير بنجاح!"},
    "my_recent": {"en": "📋 My Recent Reports", "ar": "📋 تقاريري الأخيرة"},
    
    # أنواع المخاطر
    "operational": {"en": "Operational", "ar": "تشغيلي"},
    "cyber": {"en": "Cybersecurity", "ar": "أمن سيبراني"},
    "financial": {"en": "Financial", "ar": "مالي"},
    "academic": {"en": "Academic", "ar": "أكاديمي"},
    "compliance": {"en": "Compliance", "ar": "امتثال"},
    "reputational": {"en": "Reputational", "ar": "سمعة"},
    
    # تقاريري
    "open_risks": {"en": "Open Risks", "ar": "مخاطر مفتوحة"},
    "closed": {"en": "Closed", "ar": "مغلقة"},
    
    # Assigned
    "new_tab": {"en": "🆕 New", "ar": "🆕 جديد"},
    "progress_tab": {"en": "⏳ In Progress", "ar": "⏳ قيد المعالجة"},
    "done_tab": {"en": "✅ Done", "ar": "✅ مكتمل"},
    "your_response": {"en": "✍️ Your Response", "ar": "✍️ ردك"},
    "solution": {"en": "Solution / Actions Taken", "ar": "الحل / الإجراءات المتخذة"},
    "status": {"en": "Status", "ar": "الحالة"},
    "exp_date": {"en": "Expected Completion Date", "ar": "تاريخ الانتهاء المتوقع"},
    "evidence": {"en": "Attach Evidence (Optional)", "ar": "إرفاق دليل (اختياري)"},
    "send_admin": {"en": "📤 Send to Admin", "ar": "📤 إرسال للإدارة"},
    "sent_success": {"en": "✅ Sent to administrator!", "ar": "✅ تم إرسال الرد للإدارة!"},
    
    # المستخدمون
    "users_mgmt": {"en": "👥 Users Management", "ar": "👥 إدارة المستخدمين"},
    "total_users": {"en": "Total Users", "ar": "إجمالي المستخدمين"},
    "active": {"en": "Active", "ar": "نشط"},
    "inactive": {"en": "Inactive", "ar": "غير نشط"},
    "add_user": {"en": "➕ Add User", "ar": "➕ إضافة مستخدم"},
    
    # السجل
    "history_title": {"en": "📜 Event History", "ar": "📜 سجل الأحداث"},
    "total_events": {"en": "Total Events", "ar": "إجمالي الأحداث"},
    "today_events": {"en": "Today's Events", "ar": "أحداث اليوم"},
    "hourly": {"en": "Hourly Updates", "ar": "تحديثات ساعة"},
    "active_users": {"en": "Active Users", "ar": "مستخدمون نشطون"},
    
    # الإعدادات
    "profile": {"en": "👤 Profile", "ar": "👤 الملف الشخصي"},
    "photo": {"en": "📷 Profile Photo", "ar": "📷 صورة شخصية"},
    "full_name": {"en": "Full Name", "ar": "الاسم الكامل"},
    "emp_id": {"en": "Employee ID", "ar": "الرقم الوظيفي"},
    "email": {"en": "Email Address", "ar": "البريد الإلكتروني"},
    "department": {"en": "Department", "ar": "القسم"},
    "save": {"en": "💾 Save Changes", "ar": "💾 حفظ التغييرات"},
    "language": {"en": "🌐 Language", "ar": "🌐 اللغة"},
    "notifications": {"en": "🔔 Notifications", "ar": "🔔 الإشعارات"},
    "notif_new": {"en": "Email on new report", "ar": "بريد عند تقرير جديد"},
    "notif_status": {"en": "Email when status changes", "ar": "بريد عند تغيير الحالة"},
    "notif_weekly": {"en": "Weekly summary", "ar": "ملخص أسبوعي"},
    "security": {"en": "🔒 Security", "ar": "🔒 الأمان"},
    "current_pass": {"en": "Current Password", "ar": "كلمة المرور الحالية"},
    "new_pass": {"en": "New Password", "ar": "كلمة المرور الجديدة"},
    "confirm_pass": {"en": "Confirm Password", "ar": "تأكيد كلمة المرور"},
    "update_pass": {"en": "🔑 Update Password", "ar": "🔑 تحديث كلمة المرور"},
}

def t(key):
    """ترجمة النص حسب اللغة المختارة"""
    return TR.get(key, {}).get(st.session_state.lang, key)

# ============================================
# 📊 البيانات التجريبية (تتغير حسب اللغة)
# ============================================
def get_reports():
    lang = st.session_state.lang
    if lang == "ar":
        return pd.DataFrame({
            "ID": ["RPT-001", "RPT-002", "RPT-003", "RPT-004", "RPT-005"],
            "العنوان": ["تسرب مياه في المختبر 2", "محاولات دخول مشبوهة", "تجاوز الميزانية", 
                      "حضور منخفض", "ترخيص برنامج منتهي"],
            "النوع": ["تشغيلي", "أمن سيبراني", "مالي", "تشغيلي", "امتثال"],
            "الموقع": ["مبنى المختبر 2", "البوابة الإلكترونية", "الورش", "مركز التدريب", "قسم IT"],
            "المُبلِّغ": ["سالم الحارثي", "فاطمة الريامي", "خالد السعدي", "نصرم الرياهي", "ناصر الرياهي"],
            "التاريخ": ["12 مايو 2024", "13 مايو 2024", "14 مايو 2024", "15 مايو 2024", "16 مايو 2024"],
            "الحالة": ["جديد", "أُرسل للمسؤول", "قيد المعالجة", "مكتمل", "مغلق"]
        })
    else:
        return pd.DataFrame({
            "ID": ["RPT-001", "RPT-002", "RPT-003", "RPT-004", "RPT-005"],
            "Title": ["Water leak in Lab 2", "Suspicious login attempts", "Budget overspend", 
                     "Low attendance", "Outdated software license"],
            "Risk Type": ["Operational", "Cybersecurity", "Financial", "Operational", "Compliance"],
            "Location": ["Lab 2 Building", "Online Portal", "Workshops", "Training Center", "IT Department"],
            "Reported By": ["Salim Al Harthi", "Fatima Al Riyami", "Khalid Al Saadi", 
                           "Nasrym Al Riwahi", "Nasser Al Riwahi"],
            "Date": ["12 May 2024", "13 May 2024", "14 May 2024", "15 May 2024", "16 May 2024"],
            "Status": ["New", "Sent to Responsible", "In Progress", "Done", "Closed"]
        })

# ============================================
# 🔐 صفحة تسجيل الدخول
# ============================================
if "logged" not in st.session_state:
    st.session_state.logged = False

if not st.session_state.logged:
    # زر تبديل اللغة في الأعلى
    lang_col1, lang_col2 = st.columns([5, 1])
    with lang_col2:
        current_lang = st.session_state.lang
        lang_options = ["العربية" if current_lang == "en" else "English"]
        new_lang = st.selectbox("Language", lang_options, label_visibility="collapsed", key="login_lang")
        if (current_lang == "ar" and new_lang == "English") or (current_lang == "en" and new_lang == "العربية"):
            st.session_state.lang = "en" if new_lang == "English" else "ar"
            st.rerun()
    
    st.markdown(f"""
    <div class="header">
        <h1>🛡️ {t('sys_name')}</h1>
        <span>{t('org')}</span>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        with st.container(border=True):
            st.markdown(f"### {t('login')}")
            user = st.text_input(t('user_email'), key="login_user")
            pwd = st.text_input(t('password'), type="password", key="login_pass")
            role = st.selectbox(t('role'), 
                [t('role_user'), t('role_admin'), t('role_resp')], key="login_role")
            
            if st.button(t('login_btn'), use_container_width=True, key="btn_login"):
                if user and pwd:
                    st.session_state.logged = True
                    st.session_state.user = user
                    st.session_state.role = role
                    st.rerun()
                else:
                    st.error(t('bad_login'))
            
            st.caption(t('demo_hint'))
    
    with col2:
        st.markdown("<br><br>", unsafe_allow_html=True)
        st.markdown(f"""
        <div style="background:white; border-radius:15px; padding:40px; text-align:center;
                    box-shadow:0 8px 20px rgba(0,0,0,0.1);">
            <h2 style="color:{PRIMARY};">🏛️ {t('uni_name')}</h2>
            <p style="color:#666; font-size:1.1rem; margin-top:20px;">{t('location')}</p>
        </div>
        """, unsafe_allow_html=True)
    st.stop()

# ============================================
# 🏠 الشريط العلوي (بعد الدخول)
# ============================================
lang_col1, lang_col2, lang_col3 = st.columns([4, 1, 1])
with lang_col2:
    current_lang = st.session_state.lang
    lang_options = ["العربية" if current_lang == "en" else "English"]
    new_lang = st.selectbox("Language", lang_options, label_visibility="collapsed", key="main_lang")
    if (current_lang == "ar" and new_lang == "English") or (current_lang == "en" and new_lang == "العربية"):
        st.session_state.lang = "en" if new_lang == "English" else "ar"
        st.rerun()

with lang_col3:
    st.markdown(f"<div style='text-align:right; padding-top:10px;'>🔔</div>", unsafe_allow_html=True)

st.markdown(f"""
<div class="header">
    <div style="display:flex; justify-content:space-between; align-items:center;">
        <div>
            <h1>🛡️ UTAS RMS</h1>
            <span>{t('welcome')}, {st.session_state.user} 👋 ({st.session_state.role})</span>
        </div>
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
        t('menu'),
        [t('dashboard'), t('report_risk'), t('my_reports'), 
         t('assigned'), t('users'), t('history'), t('settings')],
        label_visibility="collapsed"
    )
    st.markdown("---")
    if st.button(t('logout'), use_container_width=True, key="btn_logout"):
        st.session_state.logged = False
        st.rerun()

# ============================================
# 📊 لوحة التحكم
# ============================================
if page == t('dashboard'):
    st.title(t('dashboard'))
    
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(f'<div class="stat-card"><h3>{t("total_reports")}</h3><h1>128</h1></div>', unsafe_allow_html=True)
    with c2:
        st.markdown(f'<div class="stat-card"><h3>{t("new")}</h3><h1 style="color:#3B82F6">12</h1></div>', unsafe_allow_html=True)
    with c3:
        st.markdown(f'<div class="stat-card"><h3>{t("in_progress")}</h3><h1 style="color:#F59E0B">34</h1></div>', unsafe_allow_html=True)
    with c4:
        st.markdown(f'<div class="stat-card"><h3>{t("resolved")}</h3><h1 style="color:#10B981">82</h1></div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    chart1, chart2 = st.columns(2)
    with chart1:
        st.subheader(t('risk_distribution'))
        reports_df = get_reports()
        type_col = "النوع" if st.session_state.lang == "ar" else "Risk Type"
        type_counts = reports_df[type_col].value_counts()
        fig_pie = px.pie(
            names=type_counts.index, values=type_counts.values, hole=0.5,
            color_discrete_sequence=[PRIMARY, SECONDARY, "#3B82F6", "#10B981", "#F59E0B"]
        )
        st.plotly_chart(fig_pie, use_container_width=True)
    
    with chart2:
        st.subheader(t('monthly_trend'))
        months_ar = ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو"]
        months_en = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
        months = months_ar if st.session_state.lang == "ar" else months_en
        fig_line = px.line(
            x=months, y=[2, 3, 3, 5, 7, 6], markers=True,
            color_discrete_sequence=[PRIMARY]
        )
        st.plotly_chart(fig_line, use_container_width=True)
    
    st.subheader(t('recent_reports'))
    st.dataframe(reports_df, use_container_width=True, hide_index=True)

# ============================================
# ⚠️ إبلاغ عن خطر
# ============================================
elif page == t('report_risk'):
    st.title(t('report_risk'))
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        with st.form("risk_form"):
            st.text_input(t('risk_title'), key="risk_title")
            st.selectbox(t('risk_type'), 
                [t('operational'), t('cyber'), t('financial'), 
                 t('academic'), t('compliance'), t('reputational')], key="risk_type_val")
            st.text_input(t('location_dept'), key="risk_loc")
            st.date_input(t('date_time'), date.today(), key="risk_date")
            st.text_area(t('risk_desc'), height=120, key="risk_desc")
            st.file_uploader(t('attach_img'), type=["png", "jpg"], key="risk_img")
            
            c1, c2 = st.columns(2)
            with c1:
                submitted = st.form_submit_button(t('submit'), use_container_width=True)
            with c2:
                st.form_submit_button(t('cancel'), use_container_width=True)
            
            if submitted:
                st.success(t('success'))
    
    with col2:
        st.markdown(f"### {t('my_recent')}")
        st.markdown(f"""
        <div class="stat-card" style="border-bottom-color:#3B82F6;">
            <b>{"تسرب مياه في المختبر 2" if st.session_state.lang=="ar" else "Water leak in Lab 2"}</b><br>
            <span class="badge badge-new">{t('new')}</span>
        </div>
        """, unsafe_allow_html=True)
        st.markdown(f"""
        <div class="stat-card" style="border-bottom-color:#10B981;">
            <b>{"محاولات دخول مشبوهة" if st.session_state.lang=="ar" else "Suspicious login"}</b><br>
            <span class="badge badge-done">{t('resolved')}</span>
        </div>
        """, unsafe_allow_html=True)

# ============================================
# 📋 تقاريري
# ============================================
elif page == t('my_reports'):
    st.title(t('my_reports'))
    
    c1, c2, c3, c4 = st.columns(4)
    c1.metric(t('total_reports'), "42")
    c2.metric(t('open_risks'), "15")
    c3.metric(t('in_progress'), "18")
    c4.metric(t('closed'), "9")
    
    st.markdown("---")
    st.dataframe(get_reports(), use_container_width=True, hide_index=True)

# ============================================
# 📥 التقارير المُسندة
# ============================================
elif page == t('assigned'):
    st.title(t('assigned'))
    
    tab1, tab2, tab3 = st.tabs([t('new_tab'), t('progress_tab'), t('done_tab')])
    
    with tab2:
        st.markdown("### 📄 RPT-2025-0042")
        st.markdown(f"- **{t('risk_type')}:** {t('operational')}")
        st.markdown(f"- **{t('location_dept')}:** {t('location_dept')}")
        
        st.markdown("---")
        st.markdown(f"### {t('your_response')}")
        st.text_area(t('solution'), height=100, key="response_sol")
        st.radio(t('status'), [t('in_progress'), t('done')], horizontal=True, key="response_status")
        st.date_input(t('exp_date'), key="response_date")
        st.file_uploader(t('evidence'), type=["png", "jpg"], key="response_evidence")
        
        if st.button(t('send_admin'), use_container_width=True, key="btn_send"):
            st.success(t('sent_success'))

# ============================================
# 👥 المستخدمون
# ============================================
elif page == t('users'):
    st.title(t('users_mgmt'))
    
    if st.session_state.lang == "ar":
        users = pd.DataFrame({
            "الاسم": ["سالم الحارثي", "فاطمة الريامي", "خالد السعدي", "ناصر الرياهي"],
            "البريد": ["salim@utas.edu.om", "fatima@utas.edu.om", "khalid@utas.edu.om", "nasser@utas.edu.om"],
            "الصلاحية": ["مدير نظام", "مستخدم", "شخص مسؤول", "مستخدم"],
            "القسم": ["IT", "أكاديمي", "مالي", "مكتبة"],
            "الحالة": ["نشط", "نشط", "نشط", "غير نشط"]
        })
    else:
        users = pd.DataFrame({
            "Name": ["Salim Al Harthi", "Fatima Al Riyami", "Khalid Al Saadi", "Nasser Al Riwahi"],
            "Email": ["salim@utas.edu.om", "fatima@utas.edu.om", "khalid@utas.edu.om", "nasser@utas.edu.om"],
            "Role": ["Administrator", "User", "Responsible Person", "User"],
            "Department": ["IT", "Academic", "Finance", "Library"],
            "Status": ["Active", "Active", "Active", "Inactive"]
        })
    
    c1, c2, c3 = st.columns(3)
    c1.metric(t('total_users'), "45")
    c2.metric(t('active'), "38")
    c3.metric(t('inactive'), "7")
    
    st.markdown("---")
    st.dataframe(users, use_container_width=True, hide_index=True)
    st.button(t('add_user'), use_container_width=True)

# ============================================
# 📜 السجل
# ============================================
elif page == t('history'):
    st.title(t('history_title'))
    
    c1, c2, c3, c4 = st.columns(4)
    c1.metric(t('total_events'), "1,245")
    c2.metric(t('today_events'), "34")
    c3.metric(t('hourly'), "12")
    c4.metric(t('active_users'), "48")
    
    st.markdown("---")
    
    if st.session_state.lang == "ar":
        history = pd.DataFrame({
            "التاريخ": ["2024/05/20", "2024/05/19", "2024/05/18", "2024/05/17", "2024/05/16"],
            "المعرف": ["R-1024", "R-1023", "R-1022", "R-1021", "R-1020"],
            "المستخدم": ["سالم الحارثي", "فاطمة الريامي", "المدير", "فاطمة الحارثي", "فاطمة الريامي"],
            "الوصف": ["تم تحديث حالة المخاطر", "تم إضافة مرفق", "تم تعيين المسؤول", "تمت مراجعة التقرير", "تم إنشاء تقرير جديد"]
        })
    else:
        history = pd.DataFrame({
            "Date": ["2024/05/20", "2024/05/19", "2024/05/18", "2024/05/17", "2024/05/16"],
            "ID": ["R-1024", "R-1023", "R-1022", "R-1021", "R-1020"],
            "User": ["Salim Al Harthi", "Fatima Al Riyami", "Admin", "Fatima Al Harthi", "Fatima Al Riyami"],
            "Description": ["Updated risk status", "Added attachment", "Assigned responsible", 
                           "Reviewed report", "Created new report"]
        })
    
    st.dataframe(history, use_container_width=True, hide_index=True)

# ============================================
# ⚙️ الإعدادات
# ============================================
elif page == t('settings'):
    st.title(t('settings'))
    
    st.subheader(t('profile'))
    col1, col2 = st.columns([1, 2])
    with col1:
        st.markdown(t('photo'))
        st.file_uploader("", type=["png", "jpg"], label_visibility="collapsed", key="profile_photo")
    with col2:
        st.text_input(t('full_name'), "أحمد البلوشي" if st.session_state.lang=="ar" else "Ahmed Al Balushi", key="settings_name")
        st.text_input(t('emp_id'), "UTAS-84729", key="settings_empid")
        st.text_input(t('email'), "ahmed@utas.edu.om", key="settings_email")
        st.selectbox(t('department'), 
            ["كلية الهندسة", "IT", "أكاديمي"] if st.session_state.lang=="ar" 
            else ["College of Engineering", "IT", "Academic"], key="settings_dept")
    
    st.button(t('save'), use_container_width=True, key="btn_save")
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader(t('language'))
        st.radio("", ["English", "العربية"], 
                 horizontal=True, key="settings_lang",
                 index=0 if st.session_state.lang=="en" else 1)
        if st.session_state.settings_lang == "العربية" and st.session_state.lang != "ar":
            st.session_state.lang = "ar"
            st.rerun()
        elif st.session_state.settings_lang == "English" and st.session_state.lang != "en":
            st.session_state.lang = "en"
            st.rerun()
        
        st.subheader(t('notifications'))
        st.toggle(t('notif_new'), value=True, key="notif_new")
        st.toggle(t('notif_status'), value=True, key="notif_status")
        st.toggle(t('notif_weekly'), value=False, key="notif_weekly")
    
    with col2:
        st.subheader(t('security'))
        st.text_input(t('current_pass'), type="password", key="sec_current")
        st.text_input(t('new_pass'), type="password", key="sec_new")
        st.text_input(t('confirm_pass'), type="password", key="sec_confirm")
        st.button(t('update_pass'), use_container_width=True, key="btn_update_pass")
