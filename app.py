import streamlit as st
import pandas as pd
from datetime import date

# ============================================
# 🎨 ألوان جديدة (أخضر زمردي + رمادي داكن)
# ============================================
PRIMARY = "#0D7377"      # أخضر زمردي
SECONDARY = "#14A085"    # أخضر فاتح
DARK = "#2C3E50"         # رمادي داكن
LIGHT = "#ECF0F1"        # رمادي فاتح
ACCENT = "#E74C3C"       # أحمر للتنبيهات

st.set_page_config(page_title="UTAS Risk System", page_icon="🛡️", layout="wide")

# ============================================
# 💄 تنسيقات CSS جديدة
# ============================================
st.markdown(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;700&display=swap');
    
    * {{ font-family: 'Cairo', sans-serif; }}
    
    [data-testid="stAppViewContainer"] {{
        background: linear-gradient(135deg, #ECF0F1 0%, #BDC3C7 100%);
    }}
    
    /* شريط علوي دائري */
    .top-header {{
        background: linear-gradient(90deg, {PRIMARY} 0%, {SECONDARY} 100%);
        color: white;
        padding: 25px 35px;
        border-radius: 20px;
        box-shadow: 0 10px 30px rgba(13,115,119,0.3);
        margin-bottom: 30px;
    }}
    .top-header h1 {{ color: white; margin: 0; font-size: 2rem; }}
    .top-header span {{ font-size: 1rem; opacity: 0.95; }}
    
    /* بطاقات دائرية */
    .round-card {{
        background: white;
        padding: 30px;
        border-radius: 25px;
        box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        text-align: center;
        border: 3px solid {PRIMARY};
        transition: all 0.3s;
    }}
    .round-card:hover {{ 
        transform: translateY(-8px);
        box-shadow: 0 15px 35px rgba(13,115,119,0.2);
    }}
    .round-card h3 {{ color: {DARK}; font-size: 1rem; margin-bottom: 15px; }}
    .round-card h1 {{ color: {PRIMARY}; font-size: 3rem; margin: 0; font-weight: 800; }}
    
    /* أزرار دائرية */
    .stButton > button {{
        background: linear-gradient(90deg, {PRIMARY}, {SECONDARY});
        color: white;
        border: none;
        border-radius: 30px;
        font-weight: 700;
        padding: 15px 35px;
        box-shadow: 0 6px 15px rgba(13,115,119,0.3);
        font-size: 1rem;
    }}
    .stButton > button:hover {{
        background: linear-gradient(90deg, {SECONDARY}, {PRIMARY});
        transform: scale(1.05);
    }}
    
    /* شارات دائرية */
    .round-badge {{
        display: inline-block;
        padding: 8px 22px;
        border-radius: 25px;
        font-weight: 700;
        font-size: 0.9rem;
        color: white;
        box-shadow: 0 4px 10px rgba(0,0,0,0.15);
    }}
    .badge-new {{ background: linear-gradient(90deg, #3498DB, #5DADE2); }}
    .badge-progress {{ background: linear-gradient(90deg, #F39C12, #F1C40F); }}
    .badge-done {{ background: linear-gradient(90deg, #27AE60, #2ECC71); }}
    .badge-closed {{ background: linear-gradient(90deg, #7F8C8D, #95A5A6); }}
    
    /* حاويات بحدود دائرية */
    .rounded-container {{
        background: white;
        padding: 25px;
        border-radius: 20px;
        box-shadow: 0 6px 20px rgba(0,0,0,0.08);
        margin-bottom: 20px;
    }}
    
    h1, h2, h3 {{ color: {DARK}; font-weight: 700; }}
</style>
""", unsafe_allow_html=True)

# ============================================
# 📊 بيانات تجريبية
# ============================================
reports = pd.DataFrame({
    "ID": ["RPT-001", "RPT-002", "RPT-003", "RPT-004", "RPT-005"],
    "العنوان": ["تسرب مياه في المختبر 2", "محاولات دخول مشبوهة", "تجاوز الميزانية", 
               "حضور منخفض", "ترخيص برنامج منتهي"],
    "النوع": ["تشغيلي", "أمن سيبراني", "مالي", "تشغيلي", "امتثال"],
    "الموقع": ["مبنى المختبر 2", "البوابة الإلكترونية", "الورش", "مركز التدريب", "قسم IT"],
    "المُبلِّغ": ["سالم الحارثي", "فاطمة الريامي", "خالد السعدي", "نصرم الرياهي", "ناصر الرياهي"],
    "التاريخ": ["12 مايو 2024", "13 مايو 2024", "14 مايو 2024", "15 مايو 2024", "16 مايو 2024"],
    "الحالة": ["جديد", "أُرسل للمسؤول", "قيد المعالجة", "مكتمل", "مغلق"]
})

# ============================================
# 🔐 تسجيل الدخول
# ============================================
if "logged" not in st.session_state:
    st.session_state.logged = False

if not st.session_state.logged:
    st.markdown(f"""
    <div class="top-header">
        <h1>🛡️ UTAS Risk Management System</h1>
        <span>نظام إدارة المخاطر - جامعة العلوم التطبيقية والتقنية - صلالة</span>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        with st.container(border=True):
            st.markdown("### 🔐 تسجيل الدخول")
            user = st.text_input("اسم المستخدم أو البريد الإلكتروني", key="login_user")
            pwd = st.text_input("كلمة المرور", type="password", key="login_pass")
            role = st.selectbox("الصلاحية", ["مستخدم", "مدير نظام", "شخص مسؤول"], key="login_role")
            
            if st.button("دخول", use_container_width=True, key="btn_login"):
                if user and pwd:
                    st.session_state.logged = True
                    st.session_state.user = user
                    st.rerun()
                else:
                    st.error("الرجاء إدخال اسم المستخدم وكلمة المرور")
            
            st.caption("💡 للتجربة: admin / admin123")
    
    with col2:
        st.markdown("<br><br>", unsafe_allow_html=True)
        st.markdown(f"""
        <div class="rounded-container" style="text-align:center; padding:50px;">
            <h2 style="color:{PRIMARY}; font-size:2rem;">🏛️ جامعة العلوم التطبيقية والتقنية</h2>
            <h3 style="color:{DARK}; font-size:1.5rem;">University of Technology and Applied Sciences</h3>
            <p style="color:#666; font-size:1.2rem; margin-top:20px;">📍 صلالة - سلطنة عُمان</p>
        </div>
        """, unsafe_allow_html=True)
    st.stop()

# ============================================
# 🏠 الشريط العلوي
# ============================================
st.markdown(f"""
<div class="top-header">
    <div style="display:flex; justify-content:space-between; align-items:center;">
        <div>
            <h1 style="font-size:1.8rem;">🛡️ UTAS RMS</h1>
            <span style="font-size:1.1rem;">مرحباً، {st.session_state.user} 👋</span>
        </div>
        <div style="font-size:1.5rem;">🔔</div>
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
        "القائمة",
        ["📊 لوحة التحكم", "⚠️ إبلاغ عن خطر", "📋 تقاريري", 
         "📥 التقارير المُسندة", "👥 المستخدمون", "📜 السجل", "⚙️ الإعدادات"],
        label_visibility="collapsed"
    )
    st.markdown("---")
    if st.button("🚪 تسجيل الخروج", use_container_width=True, key="btn_logout"):
        st.session_state.logged = False
        st.rerun()

# ============================================
# 📊 لوحة التحكم
# ============================================
if page == "📊 لوحة التحكم":
    st.title("📊 لوحة التحكم")
    
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown('<div class="round-card"><h3>إجمالي التقارير</h3><h1>128</h1></div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="round-card"><h3>جديد</h3><h1 style="color:#3498DB">12</h1></div>', unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="round-card"><h3>قيد المعالجة</h3><h1 style="color:#F39C12">34</h1></div>', unsafe_allow_html=True)
    with c4:
        st.markdown('<div class="round-card"><h3>تم الحل</h3><h1 style="color:#27AE60">82</h1></div>', unsafe_allow_html=True)
    
    st.markdown("---")
    st.subheader("📋 آخر التقارير")
    st.dataframe(reports, use_container_width=True, hide_index=True)

# ============================================
# ⚠️ إبلاغ عن خطر
# ============================================
elif page == "⚠️ إبلاغ عن خطر":
    st.title("⚠️ إبلاغ عن خطر")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        with st.form("risk_form"):
            st.text_input("عنوان الخطر", key="risk_title")
            st.selectbox("نوع الخطر", ["تشغيلي", "أمن سيبراني", "مالي", "أكاديمي", "امتثال", "سمعة"], key="risk_type")
            st.text_input("الموقع / القسم", key="risk_loc")
            st.date_input("التاريخ", date.today(), key="risk_date")
            st.text_area("وصف الخطر", height=120, key="risk_desc")
            st.file_uploader("إرفاق صورة (اختياري)", type=["png", "jpg"], key="risk_img")
            
            c1, c2 = st.columns(2)
            with c1:
                submitted = st.form_submit_button("✅ إرسال التقرير", use_container_width=True)
            with c2:
                st.form_submit_button("❌ إلغاء", use_container_width=True)
            
            if submitted:
                st.success("✅ تم إرسال التقرير بنجاح!")
    
    with col2:
        st.markdown("### 📋 تقاريري الأخيرة")
        st.markdown("""
        <div class="round-card" style="border-color:#3498DB;">
            <b>تسرب مياه في المختبر 2</b><br>
            <span class="round-badge badge-new">جديد</span>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("""
        <div class="round-card" style="border-color:#27AE60;">
            <b>محاولات دخول مشبوهة</b><br>
            <span class="round-badge badge-done">مكتمل</span>
        </div>
        """, unsafe_allow_html=True)

# ============================================
# 📋 تقاريري
# ============================================
elif page == "📋 تقاريري":
    st.title("📋 تقاريري")
    
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("إجمالي التقارير", "42")
    c2.metric("مخاطر مفتوحة", "15")
    c3.metric("قيد المعالجة", "18")
    c4.metric("مغلقة", "9")
    
    st.markdown("---")
    st.dataframe(reports, use_container_width=True, hide_index=True)

# ============================================
# 📥 التقارير المُسندة
# ============================================
elif page == "📥 التقارير المُسندة":
    st.title("📥 التقارير المُسندة")
    
    tab1, tab2, tab3 = st.tabs(["🆕 جديد", "⏳ قيد المعالجة", "✅ مكتمل"])
    
    with tab2:
        st.markdown("### 📄 RPT-2025-0042: تسرب مياه في المختبر 2")
        st.markdown("- **النوع:** تشغيلي")
        st.markdown("- **الموقع:** المبنى الرئيسي، المختبر 2")
        st.markdown("- **ملاحظة الإدارة:** الرجاء التحقيق والتحديث.")
        
        st.markdown("---")
        st.markdown("### ✍️ ردك")
        st.text_area("الحل / الإجراءات المتخذة", height=100, key="response_sol")
        st.radio("الحالة", ["قيد المعالجة", "مكتمل"], horizontal=True, key="response_status")
        st.date_input("تاريخ الانتهاء المتوقع", key="response_date")
        st.file_uploader("إرفاق دليل (اختياري)", type=["png", "jpg"], key="response_evidence")
        
        if st.button("📤 إرسال للإدارة", use_container_width=True, key="btn_send"):
            st.success("✅ تم إرسال الرد للإدارة!")

# ============================================
# 👥 المستخدمون
# ============================================
elif page == "👥 المستخدمون":
    st.title("👥 إدارة المستخدمين")
    
    users = pd.DataFrame({
        "الاسم": ["سالم الحارثي", "فاطمة الريامي", "خالد السعدي", "ناصر الرياهي"],
        "البريد": ["salim@utas.edu.om", "fatima@utas.edu.om", "khalid@utas.edu.om", "nasser@utas.edu.om"],
        "الصلاحية": ["مدير نظام", "مستخدم", "شخص مسؤول", "مستخدم"],
        "القسم": ["IT", "أكاديمي", "مالي", "مكتبة"],
        "الحالة": ["نشط", "نشط", "نشط", "غير نشط"]
    })
    
    c1, c2, c3 = st.columns(3)
    c1.metric("إجمالي المستخدمين", "45")
    c2.metric("نشط", "38")
    c3.metric("غير نشط", "7")
    
    st.markdown("---")
    st.dataframe(users, use_container_width=True, hide_index=True)
    st.button("➕ إضافة مستخدم", use_container_width=True)

# ============================================
# 📜 السجل
# ============================================
elif page == "📜 السجل":
    st.title("📜 سجل الأحداث")
    
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("إجمالي الأحداث", "1,245")
    c2.metric("أحداث اليوم", "34")
    c3.metric("تحديثات ساعة", "12")
    c4.metric("مستخدمون نشطون", "48")
    
    st.markdown("---")
    
    history = pd.DataFrame({
        "التاريخ": ["2024/05/20", "2024/05/19", "2024/05/18", "2024/05/17", "2024/05/16"],
        "المعرف": ["R-1024", "R-1023", "R-1022", "R-1021", "R-1020"],
        "المستخدم": ["سالم الحارثي", "فاطمة الريامي", "المدير", "فاطمة الحارثي", "فاطمة الريامي"],
        "الوصف": ["تم تحديث حالة المخاطر", "تم إضافة مرفق", "تم تعيين المسؤول", "تمت مراجعة التقرير", "تم إنشاء تقرير جديد"]
    })
    
    st.dataframe(history, use_container_width=True, hide_index=True)

# ============================================
# ⚙️ الإعدادات
# ============================================
elif page == "⚙️ الإعدادات":
    st.title("⚙️ الإعدادات")
    
    st.subheader("👤 الملف الشخصي")
    col1, col2 = st.columns([1, 2])
    with col1:
        st.markdown("📷 صورة شخصية")
        st.file_uploader("", type=["png", "jpg"], label_visibility="collapsed", key="profile_photo")
    with col2:
        st.text_input("الاسم الكامل", "أحمد البلوشي", key="settings_name")
        st.text_input("الرقم الوظيفي", "UTAS-84729", key="settings_empid")
        st.text_input("البريد الإلكتروني", "ahmed@utas.edu.om", key="settings_email")
        st.selectbox("القسم", ["كلية الهندسة", "IT", "أكاديمي"], key="settings_dept")
    
    st.button("💾 حفظ التغييرات", use_container_width=True, key="btn_save")
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("🌐 اللغة")
        st.radio("اختر اللغة", ["English", "العربية"], horizontal=True, key="settings_lang")
        
        st.subheader("🔔 الإشعارات")
        st.toggle("بريد عند تقرير جديد", value=True, key="notif_new")
        st.toggle("بريد عند تغيير الحالة", value=True, key="notif_status")
        st.toggle("ملخص أسبوعي", value=False, key="notif_weekly")
    
    with col2:
        st.subheader("🔒 الأمان")
        st.text_input("كلمة المرور الحالية", type="password", key="sec_current")
        st.text_input("كلمة المرور الجديدة", type="password", key="sec_new")
        st.text_input("تأكيد كلمة المرور", type="password", key="sec_confirm")
        st.button("🔑 تحديث كلمة المرور", use_container_width=True, key="btn_update_pass")
