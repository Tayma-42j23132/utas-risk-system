import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date

# ============================================
# 🎨 إعدادات الصفحة
# ============================================
st.set_page_config(
    page_title="UTAS Risk Management",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ألوان جديدة ومختلفة (أخضر زمردي + ذهبي)
PRIMARY = "#0D7377"      # أخضر زمردي
SECONDARY = "#FFC107"    # ذهبي
DARK = "#1A1A2E"         # كحلي غامق جداً
LIGHT = "#F0F4F8"        # رمادي فاتح

# ============================================
# 💄 تنسيقات CSS جديدة
# ============================================
st.markdown(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Tajawal:wght@400;700&display=swap');
    
    * {{ font-family: 'Tajawal', sans-serif; }}
    
    [data-testid="stAppViewContainer"] {{
        background: linear-gradient(135deg, #F0F4F8 0%, #E8EEF7 100%);
    }}
    
    /* الشريط العلوي الجديد */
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
    
    /* البطاقات الجديدة */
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
    
    /* الأزرار الجديدة */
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
    
    /* شارات الحالة الجديدة */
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
    .badge-closed {{ background: linear-gradient(90deg, #6B7280, #9CA3AF); }}
    
    h1, h2, h3 {{ color: {DARK}; }}
</style>
""", unsafe_allow_html=True)

# ============================================
# 📊 البيانات التجريبية
# ============================================
reports = pd.DataFrame({
    "ID": ["RPT-001", "RPT-002", "RPT-003", "RPT-004", "RPT-005"],
    "Title": ["تسرب مياه في المختبر 2", "محاولات دخول مشبوهة", "تجاوز الميزانية", 
              "حضور منخفض", "ترخيص برنامج منتهي"],
    "Risk Type": ["تشغيلي", "أمن سيبراني", "مالي", "تشغيلي", "امتثال"],
    "Location": ["مبنى المختبر 2", "البوابة الإلكترونية", "الورش", "مركز التدريب", "قسم IT"],
    "Reported By": ["سالم الحارثي", "فاطمة الريامي", "خالد السعدي", "نصرم الرياهي", "ناصر الرياهي"],
    "Date": ["12 مايو 2024", "13 مايو 2024", "14 مايو 2024", "15 مايو 2024", "16 مايو 2024"],
    "Status": ["جديد", "أُرسل للمسؤول", "قيد المعالجة", "مكتمل", "مغلق"]
})

# ============================================
# 🔐 تسجيل الدخول
# ============================================
if "logged" not in st.session_state:
    st.session_state.logged = False

if not st.session_state.logged:
    st.markdown(f"""
    <div class="header">
        <h1>🛡️ UTAS Risk Management System</h1>
        <span>نظام إدارة المخاطر - جامعة العلوم التطبيقية والتقنية - صلالة</span>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        with st.container(border=True):
            st.markdown("### 🔐 تسجيل الدخول")
            user = st.text_input("اسم المستخدم أو البريد الإلكتروني")
            pwd = st.text_input("كلمة المرور", type="password")
            role = st.selectbox("الصلاحية", ["مستخدم", "مدير نظام", "شخص مسؤول"])
            
            if st.button("دخول", use_container_width=True):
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
        <div style="background:white; border-radius:15px; padding:40px; text-align:center;
                    box-shadow:0 8px 20px rgba(0,0,0,0.1);">
            <h2 style="color:{PRIMARY};">🏛️ جامعة العلوم التطبيقية والتقنية</h2>
            <h3 style="color:{DARK};">University of Technology and Applied Sciences</h3>
            <p style="color:#666; font-size:1.1rem;">📍 صلالة - سلطنة عُمان</p>
        </div>
        """, unsafe_allow_html=True)
    st.stop()

# ============================================
# 🏠 الشريط العلوي (بعد الدخول)
# ============================================
st.markdown(f"""
<div class="header">
    <div style="display:flex; justify-content:space-between; align-items:center;">
        <div>
            <h1>🛡️ UTAS RMS</h1>
            <span>مرحباً، {st.session_state.user} 👋</span>
        </div>
        <div>
            <span style="font-size:1.2rem;">🔔</span>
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
        "القائمة",
        ["📊 لوحة التحكم", "⚠️ إبلاغ عن خطر", "📋 تقاريري", 
         "📥 التقارير المُسندة", "👥 المستخدمون", "📜 السجل", "⚙️ الإعدادات"],
        label_visibility="collapsed"
    )
    st.markdown("---")
    if st.button("🚪 تسجيل الخروج", use_container_width=True):
        st.session_state.logged = False
        st.rerun()

# ============================================
# 📊 لوحة التحكم
# ============================================
if page == "📊 لوحة التحكم":
    st.title("📊 لوحة التحكم")
    
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown('<div class="stat-card"><h3>إجمالي التقارير</h3><h1>128</h1></div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="stat-card"><h3>جديد</h3><h1 style="color:#3B82F6">12</h1></div>', unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="stat-card"><h3>قيد المعالجة</h3><h1 style="color:#F59E0B">34</h1></div>', unsafe_allow_html=True)
    with c4:
        st.markdown('<div class="stat-card"><h3>تم الحل</h3><h1 style="color:#10B981">82</h1></div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    chart1, chart2 = st.columns(2)
    with chart1:
        st.subheader("📈 توزيع المخاطر حسب النوع")
        type_counts = reports["Risk Type"].value_counts()
        fig_pie = px.pie(
            names=type_counts.index, values=type_counts.values, hole=0.5,
            color_discrete_sequence=[PRIMARY, SECONDARY, "#3B82F6", "#10B981", "#F59E0B"]
        )
        st.plotly_chart(fig_pie, use_container_width=True)
    
    with chart2:
        st.subheader("📉 الاتجاه الشهري")
        fig_line = px.line(
            x=["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو"],
            y=[2, 3, 3, 5, 7, 6], markers=True,
            color_discrete_sequence=[PRIMARY]
        )
        st.plotly_chart(fig_line, use_container_width=True)
    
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
            st.text_input("عنوان الخطر")
            st.selectbox("نوع الخطر", ["تشغيلي", "أمن سيبراني", "مالي", "أكاديمي", "امتثال", "سمعة"])
            st.text_input("الموقع / القسم")
            st.date_input("التاريخ", date.today())
            st.text_area("وصف الخطر", height=120)
            st.file_uploader("إرفاق صورة (اختياري)", type=["png", "jpg"])
            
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
        <div class="stat-card" style="border-bottom-color:#3B82F6;">
            <b>تسرب مياه في المختبر 2</b><br>
            <span class="badge badge-new">جديد</span>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("""
        <div class="stat-card" style="border-bottom-color:#10B981;">
            <b>محاولات دخول مشبوهة</b><br>
            <span class="badge badge-done">مكتمل</span>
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
        st.text_area("الحل / الإجراءات المتخذة", height=100)
        st.radio("الحالة", ["قيد المعالجة", "مكتمل"], horizontal=True)
        st.date_input("تاريخ الانتهاء المتوقع")
        st.file_uploader("إرفاق دليل (اختياري)", type=["png", "jpg"])
        
        if st.button("📤 إرسال للإدارة", use_container_width=True):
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
        st.file_uploader("", type=["png", "jpg"], label_visibility="collapsed")
    with col2:
        st.text_input("الاسم الكامل", "أحمد البلوشي")
        st.text_input("الرقم الوظيفي", "UTAS-84729")
        st.text_input("البريد الإلكتروني", "ahmed@utas.edu.om")
        st.selectbox("القسم", ["كلية الهندسة", "IT", "أكاديمي"])
    
    st.button("💾 حفظ التغييرات", use_container_width=True)
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("🌐 اللغة")
        st.radio("اختر اللغة", ["English", "العربية"], horizontal=True)
        
        st.subheader("🔔 الإشعارات")
        st.toggle("بريد عند تقرير جديد", value=True)
        st.toggle("بريد عند تغيير الحالة", value=True)
        st.toggle("ملخص أسبوعي", value=False)
    
    with col2:
        st.subheader("🔒 الأمان")
        st.text_input("كلمة المرور الحالية", type="password")
        st.text_input("كلمة المرور الجديدة", type="password")
        st.text_input("تأكيد كلمة المرور", type="password")
        st.button("🔑 تحديث كلمة المرور", use_container_width=True)
