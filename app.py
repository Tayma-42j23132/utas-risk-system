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
            "العنوان": ["تسرب مياه في
