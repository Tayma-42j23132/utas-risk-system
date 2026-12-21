import os, io, base64
import streamlit as st
import pandas as pd
from datetime import date
from PIL import Image, ImageDraw
import plotly.graph_objects as go

# ============================================
# 🎨 إعدادات الصفحة
# ============================================
st.set_page_config(page_title="UTAS Risk Management", page_icon="🛡️", layout="wide")

PRIMARY = "#d35400"
SECONDARY = "#1a5276"
SECONDARY_DARK = "#0e3a57"
BG = "#f3f6fb"

BASE = os.path.dirname(os.path.abspath(__file__))
LOGO_PATH = os.path.join(BASE, "assets", "utas_logo.png")
MAP_PATH = os.path.join(BASE, "assets", "campus_map.png")
CSV_PATH = os.path.join(BASE, "data", "risk_reports.csv")

# ============================================
# 🌐 تهيئة الحالة
# ============================================
if "lang" not in st.session_state:
    st.session_state.lang = "en"
if "logged" not in st.session_state:
    st.session_state.logged = False
st.session_state.setdefault("_new_reports", [])
st.session_state.setdefault("_status", {})
st.session_state.setdefault("_replies", {})
st.session_state.setdefault("place_sel", None)
st.session_state.setdefault("map_ver", 0)

# ============================================
# 📚 قاموس الترجمة
# ============================================
T = {
    "sys_name": {"en": "RISK MANAGEMENT SYSTEM", "ar": "نظام إدارة المخاطر"},
    "org": {"en": "University of Technology and Applied Sciences - Salalah", "ar": "جامعة التقنية والعلوم التطبيقية - صلالة"},
    "login": {"en": "Login", "ar": "تسجيل الدخول"},
    "username": {"en": "Username or Email", "ar": "اسم المستخدم أو البريد"},
    "password": {"en": "Password", "ar": "كلمة المرور"},
    "role": {"en": "Role", "ar": "الصلاحية"},
    "role_user": {"en": "User", "ar": "مستخدم"},
    "role_admin": {"en": "Administrator", "ar": "مدير نظام"},
    "role_resp": {"en": "Responsible Person", "ar": "شخص مسؤول"},
    "login_btn": {"en": "Login", "ar": "دخول"},
    "forgot": {"en": "Forgot password?", "ar": "نسيت كلمة المرور؟"},
    "forgot_msg": {"en": "Please contact the system administrator.", "ar": "يرجى التواصل مع مدير النظام."},
    "visitor_btn": {"en": "Report a risk without logging in (visitor)", "ar": "الإبلاغ عن خطر دون تسجيل (زائر)"},
    "demo": {"en": "Demo: user1/user123 · admin/admin123 · elec|hse|maint|equip/resp123", "ar": "للتجربة: user1/user123 · admin/admin123 · elec|hse|maint|equip/resp123"},
    "welcome": {"en": "Welcome", "ar": "مرحباً"},
    "report": {"en": "Report a Risk", "ar": "إبلاغ عن خطر"},
    "my_reports": {"en": "My Reports", "ar": "تقاريري"},
    "recent": {"en": "My Recent Reports", "ar": "آخر بلاغاتي"},
    "reports": {"en": "Reports", "ar": "التقارير"},
    "assigned": {"en": "Assigned Reports", "ar": "التقارير المُسندة"},
    "history": {"en": "History", "ar": "السجل"},
    "track": {"en": "Track", "ar": "تتبع"},
    "users": {"en": "Users", "ar": "المستخدمون"},
    "settings": {"en": "Settings", "ar": "الإعدادات"},
    "logout": {"en": "Logout", "ar": "خروج"},
    "risk_title": {"en": "Risk Title", "ar": "عنوان الخطر"},
    "risk_type": {"en": "Risk Type", "ar": "نوع الخطر"},
    "category": {"en": "Category", "ar": "الفئة"},
    "subtype": {"en": "Sub-type", "ar": "النوع الفرعي"},
    "ai_suggest": {"en": "Not sure - let the AI suggest", "ar": "غير متأكد - دع الذكاء يقترح"},
    "ai_suggest_h": {"en": "AI Suggested Category and Priority (editable)", "ar": "تصنيف وأولوية مقترحة بالذكاء الاصطناعي (قابلة للتعديل)"},
    "loc_dept": {"en": "Location / Department", "ar": "الموقع / القسم"},
    "date_time": {"en": "Date and Time", "ar": "التاريخ والوقت"},
    "risk_desc": {"en": "Risk Description", "ar": "وصف الخطر"},
    "privacy": {"en": "Do not write names in the description.", "ar": "لا تكتب أسماء في الوصف."},
    "attach": {"en": "Attach Image (Optional)", "ar": "إرفاق صورة (اختياري)"},
    "more_details": {"en": "Additional details (helps the AI)", "ar": "تفاصيل إضافية (تساعد الذكاء)"},
    "submit": {"en": "Submit Report", "ar": "إرسال التقرير"},
    "cancel": {"en": "Cancel", "ar": "إلغاء"},
    "success": {"en": "Report submitted! Code:", "ar": "تم الإرسال! الكود:"},
    "need_fields": {"en": "Please fill title and description (min 15 chars).", "ar": "الرجاء تعبئة العنوان والوصف (15 حرف)."},
    "emergency": {"en": "If there is an immediate danger to life (fire, gas leak, electric shock), call the emergency number / campus security FIRST. This form is not an emergency line.", "ar": "إذا كان هناك خطر فوري على الحياة (حريق، تسرب غاز، صدمة كهربائية) اتصل بالطوارئ/الأمن أولاً. هذا النموذج ليس خط طوارئ."},
    "demo_banner": {"en": "DEMO DATA: all reports and accounts shown are sample data, not real incidents.", "ar": "بيانات تجريبية: جميع التقارير والحسابات المعروضة بيانات عينة وليست حوادث حقيقية."},
    "map_title": {"en": "Location on campus (optional)", "ar": "الموقع في الحرم (اختياري)"},
    "map_help": {"en": "Click a numbered building on the map, or choose it from the list. You can skip this.", "ar": "اضغط على مبنى مرقّم في الخريطة أو اختره من القائمة. يمكنك تجاوز هذه الخطوة."},
    "map_list": {"en": "Or choose from the list", "ar": "أو اختر من القائمة"},
    "map_clear": {"en": "Clear selection", "ar": "مسح الاختيار"},
    "map_none": {"en": "Not specified", "ar": "غير محدد"},
    "tab_new": {"en": "New", "ar": "جديد"},
    "tab_prog": {"en": "In Progress", "ar": "قيد المعالجة"},
    "tab_done": {"en": "Done", "ar": "مكتمل"},
    "no_reports": {"en": "No reports match.", "ar": "لا توجد تقارير مطابقة."},
    "showing": {"en": "Showing", "ar": "عرض"},
    "reports_word": {"en": "reports", "ar": "تقارير"},
    "assigned_title": {"en": "Assigned Report", "ar": "التقرير المُسند"},
    "rep_details": {"en": "Report Details", "ar": "تفاصيل البلاغ"},
    "img_prev": {"en": "Image Preview", "ar": "معاينة الصورة"},
    "no_image": {"en": "No image attached", "ar": "لا توجد صورة مرفقة"},
    "your_response": {"en": "Your Response", "ar": "ردك"},
    "solution": {"en": "Solution / Actions Taken", "ar": "الحل / الإجراءات المتخذة"},
    "status": {"en": "Status", "ar": "الحالة"},
    "exp_date": {"en": "Expected Completion Date", "ar": "تاريخ الانتهاء المتوقع"},
    "evidence": {"en": "Attach Evidence (Optional)", "ar": "إرفاق دليل (اختياري)"},
    "send_admin": {"en": "Send to Admin", "ar": "إرسال للإدارة"},
    "sent_ok": {"en": "Response sent to administrator!", "ar": "تم إرسال الرد للإدارة!"},
    "need_sol": {"en": "Please write the solution first.", "ar": "الرجاء كتابة الحل أولاً."},
    "priority": {"en": "Priority", "ar": "الأولوية"},
    "score": {"en": "Risk score", "ar": "درجة الخطر"},
    "resp_dept": {"en": "Responsible Department", "ar": "القسم المسؤول"},
    "assignee": {"en": "Assign to", "ar": "إسناد إلى"},
    "none": {"en": "None", "ar": "لا أحد"},
    "return_note": {"en": "Reason for returning (shown to the user)", "ar": "سبب الإرجاع (يظهر للمستخدم)"},
    "approve_send": {"en": "Approve and Send to Responsible", "ar": "اعتماد وإرسال للمسؤول"},
    "return_user": {"en": "Return to User", "ar": "إرجاع للمستخدم"},
    "need_reason": {"en": "Please enter a reason.", "ar": "الرجاء إدخال السبب."},
    "final_dec": {"en": "Final Decision", "ar": "القرار النهائي"},
    "no_reply": {"en": "No reply yet.", "ar": "لا يوجد رد بعد."},
    "close_report": {"en": "Close Report", "ar": "إغلاق البلاغ"},
    "more_action": {"en": "Request More Action", "ar": "طلب إجراء إضافي"},
    "add_user": {"en": "Add user", "ar": "إضافة مستخدم"},
    "del_user": {"en": "Delete selected user", "ar": "حذف المستخدم المحدد"},
    "create": {"en": "Create", "ar": "إنشاء"},
    "full_name": {"en": "Full name", "ar": "الاسم الكامل"},
    "uname": {"en": "Username", "ar": "اسم المستخدم"},
    "created_ok": {"en": "User created!", "ar": "تم إنشاء المستخدم!"},
    "need_all": {"en": "Please fill all fields.", "ar": "الرجاء تعبئة كل الحقول."},
    "ai_model": {"en": "AI model & training data", "ar": "نموذج الذكاء الاصطناعي وبيانات التدريب"},
    "ai_note": {"en": "Only human-verified, real reports should be used for training. Demo rows are excluded by default.", "ar": "يجب استخدام التقارير الحقيقية المحققة فقط للتدريب."},
    "synth_warn": {"en": "Trained on SYNTHETIC sample data, not real incidents. Do not quote scores as real accuracy.", "ar": "تم التدريب على بيانات تجريبية وليست حوادث حقيقية. لا تعتبر النتائج دقة حقيقية."},
    "download": {"en": "Download Excel", "ar": "تنزيل Excel"},
    "train_verified": {"en": "Train model on verified data", "ar": "تدريب النموذج على بيانات محققة"},
    "train_syn": {"en": "Re-train on the synthetic sample dataset", "ar": "إعادة التدريب على البيانات التجريبية"},
    "track_title": {"en": "Track a report", "ar": "تتبع تقرير"},
    "track_code": {"en": "Tracking code", "ar": "كود التتبع"},
    "not_found": {"en": "Report not found.", "ar": "التقرير غير موجود."},
    "step1": {"en": "Submitted", "ar": "مُقدَّم"},
    "step2": {"en": "Admin Approval", "ar": "اعتماد الإدارة"},
    "step3": {"en": "Responsible Action", "ar": "إجراء المسؤول"},
    "step4": {"en": "Final Decision", "ar": "القرار النهائي"},
    "all": {"en": "All", "ar": "الكل"},
    "filter_status": {"en": "Status", "ar": "الحالة"},
    "filter_cat": {"en": "Category", "ar": "الفئة"},
    "thresholds": {"en": "Proposed thresholds: 1-4 Low, 5-9 Medium, 10-16 High, 17-25 Critical.", "ar": "الحدود المقترحة: 1-4 منخفض، 5-9 متوسط، 10-16 عالي، 17-25 حرج."},
}

def t(k):
    return T.get(k, {}).get(st.session_state.lang, k)

V = {"New": "جديد", "Sent to Responsible": "أُرسل للمسؤول", "In Progress": "قيد المعالجة",
     "Done": "مكتمل", "Closed": "مغلق", "Returned": "مُعاد",
     "Chemical Hazard": "خطر كيميائي", "Fire Hazard": "خطر حريق",
     "Electrical Hazard": "خطر كهربائي", "Equipment Damage": "تلف معدات",
     "Poor Housekeeping": "سوء نظافة", "Physical Hazard": "خطر فيزيائي", "Visitor": "زائر"}

def v(x):
    return V.get(x, x) if st.session_state.lang == "ar" else x

# ============================================
# 📋 تصنيف المخاطر (Taxonomy) - 6 فئات × 59 نوع فرعي
# ============================================
TAXONOMY = {
    "Electrical Hazard": {
        "code": "EH",
        "dept": "Facilities - Electrical",
        "subtypes": [
            "EH01 - Exposed Electrical Wires", "EH02 - Damaged Electrical Cables",
            "EH03 - Electrical Short Circuit", "EH04 - Overloaded Power Sockets",
            "EH05 - Faulty Electrical Equipment", "EH06 - Electric Shock Risk",
            "EH07 - Improper Grounding", "EH08 - Wet Conditions Near Electricity",
            "EH09 - Unauthorized Electrical Work", "EH10 - High Voltage"
        ]
    },
    "Fire Hazard": {
        "code": "FH",
        "dept": "Health & Safety Office",
        "subtypes": [
            "FH01 - Flammable Material Storage", "FH02 - Gas Leakage",
            "FH03 - Blocked Emergency Exit", "FH04 - Faulty Fire Alarm System",
            "FH05 - Electrical Fire Risk", "FH06 - Smoking in Restricted Areas",
            "FH07 - Overheated Equipment", "FH08 - Lack of Fire Extinguishers",
            "FH09 - Improper Chemical Storage", "FH10 - Hot Work Activities"
        ]
    },
    "Equipment Damage": {
        "code": "ED",
        "dept": "Equipment Maintenance",
        "subtypes": [
            "ED01 - Poor Maintenance", "ED02 - Equipment Corrosion",
            "ED03 - Mechanical Failure / Improper Usage", "ED04 - Power Fluctuation Damage",
            "ED05 - Calibration Failure", "ED06 - Overloading Equipment",
            "ED07 - Water Damage", "ED08 - Software/System Failure",
            "ED09 - Aging Equipment"
        ]
    },
    "Chemical Hazard": {
        "code": "CH",
        "dept": "Health & Safety Office",
        "subtypes": [
            "CH01 - Chemical Spill", "CH02 - Toxic Gas Exposure",
            "CH03 - Corrosive Material Contact", "CH04 - Inhalation of Hazardous Vapors",
            "CH05 - Chemical Burns", "CH06 - Improper Chemical Labeling",
            "CH07 - Chemical Reaction Risk", "CH08 - Chemical Storage Failure",
            "CH09 - Hazardous Waste Exposure", "CH10 - Flammable Chemicals"
        ]
    },
    "Physical Hazard": {
        "code": "PH",
        "dept": "Facilities & Maintenance",
        "subtypes": [
            "PH01 - Falling Objects", "PH02 - Sharp Edges",
            "PH03 - Slippery Surfaces", "PH04 - Poor Lighting",
            "PH05 - Excessive Vibration", "PH06 - Extreme Temperatures",
            "PH07 - Confined Spaces", "PH08 - Flying Particles",
            "PH09 - Manual Handling Injuries", "PH10 - Unsafe Walking Area"
        ]
    },
    "Poor Housekeeping": {
        "code": "HK",
        "dept": "Facilities & Maintenance",
        "subtypes": [
            "HK01 - Cluttered Work Areas", "HK02 - Waste Accumulation",
            "HK03 - Blocked Walkways", "HK04 - Oil Spills",
            "HK05 - Unorganized Storage", "HK06 - Poor Cleaning Practices",
            "HK07 - Obstructed Emergency Exits", "HK08 - Improper Material Storage",
            "HK09 - Loose Cables on Floor", "HK10 - Overflowing Waste Bins"
        ]
    },
}

# Mapping: Category -> Default Department
CATEGORY_TO_DEPT = {cat: info["dept"] for cat, info in TAXONOMY.items()}

RISK_TYPES = list(TAXONOMY.keys())

# ============================================
# 🗺️ المباني
# ============================================
PLACES = {
    1: ("Administration & Finance (Bldg. #1)", "الإدارة والمالية (مبنى #1)", [(450, 300)]),
    2: ("Business Studies Building (BUSS.)", "مبنى إدارة الأعمال", [(550, 250)]),
    3: ("Career Guidance Building", "مبنى الإرشاد الوظيفي", [(350, 450)]),
    4: ("Chemical & Petrochemical Eng.", "الهندسة الكيميائية والبتروكيماوية", [(600, 400)]),
    5: ("Civil & Architecture Eng. (CIVL)", "الهندسة المدنية والمعمارية", [(500, 550)]),
    6: ("Electrical & Electronic Eng. (ELEC.)", "الهندسة الكهربائية والإلكترونية", [(650, 500)]),
    7: ("Information Technology Building (I.T.)", "مبنى تقنية المعلومات", [(400, 600)]),
    8: ("Library (inside I.T. Building)", "المكتبة (داخل مبنى IT)", [(500, 700)]),
    9: ("Mechanical Workshop", "الورشة الميكانيكية", [(300, 500)]),
    10: ("Multi-Purpose Building", "المبنى متعدد الأغراض", [(700, 350)]),
}

def _label(n):
    en, ar, _ = PLACES[n]
    return f"{n} - {ar if st.session_state.lang == 'ar' else en}"

def _fig(selected=None, height=340):
    if not os.path.exists(MAP_PATH):
        return None
    img = Image.open(MAP_PATH).convert("RGB")
    W, H = img.size
    xs, ys, cd, txt = [], [], [], []
    for n, (en, ar, pts) in PLACES.items():
        for x, y in pts:
            xs.append(x); ys.append(y); cd.append(n); txt.append(_label(n))
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=xs, y=ys, mode="markers", customdata=cd, text=txt,
                             hovertemplate="%{text}<extra></extra>",
                             marker=dict(size=22, color="rgba(19,49,127,0.08)", line=dict(width=0)),
                             selected=dict(marker=dict(color="rgba(244,123,32,0.0)")),
                             unselected=dict(marker=dict(opacity=1)), showlegend=False))
    if selected in PLACES:
        pts = PLACES[selected][2]
        fig.add_trace(go.Scatter(x=[p[0] for p in pts], y=[p[1] for p in pts], mode="markers", hoverinfo="skip",
                                 marker=dict(size=26, color="rgba(244,123,32,0.25)", line=dict(width=3, color="#f47b20")),
                                 showlegend=False))
    fig.update_layout(images=[dict(source=img, xref="x", yref="y", x=0, y=0, sizex=W, sizey=H, sizing="stretch",
                                   xanchor="left", yanchor="top", layer="below")],
                      xaxis=dict(range=[0, W], visible=False, fixedrange=True),
                      yaxis=dict(range=[H, 0], visible=False, fixedrange=True, scaleanchor="x"),
                      margin=dict(l=0, r=0, t=0, b=0), height=height,
                      hoverlabel=dict(font_size=13),
                      paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    return fig

def _on_map_select():
    try:
        key = f"campusmap{st.session_state.get('map_ver', 0)}"
        sel = st.session_state.get(key)
        if sel and "selection" in sel and sel["selection"].get("points"):
            pts = sel["selection"]["points"]
            if pts:
                n = pts[-1].get("customdata")
                n = n[0] if isinstance(n, (list, tuple)) else n
                if n in PLACES:
                    st.session_state["place_sel"] = int(n)
                    st.session_state["map_ver"] = st.session_state.get("map_ver", 0) + 1
                    st.rerun()
    except Exception:
        pass

def campus_map_picker():
    st.markdown(f"**📍 {t('map_title')}**")
    st.caption(t("map_help"))
    sel = st.session_state.get("place_sel")
    fig = _fig(sel)
    if fig:
        cfg = {"displayModeBar": False, "displaylogo": False, "scrollZoom": False}
        st.plotly_chart(fig, key=f"campusmap{st.session_state.get('map_ver', 0)}",
                        on_select=_on_map_select, selection_mode="points",
                        config=cfg, use_container_width=True)
    else:
        st.info("🗺️ Place campus_map.png in assets/ folder")
    c1, c2 = st.columns([3, 1], vertical_alignment="bottom")
    with c1:
        new_sel = st.selectbox(t("map_list"), [None] + list(PLACES.keys()),
                               key="place_sel_list",
                               format_func=lambda n: t("map_none") if n is None else _label(n),
                               index=0 if sel is None else list(PLACES.keys()).index(sel) + 1)
        if new_sel != sel:
            st.session_state["place_sel"] = new_sel
            st.session_state["map_ver"] = st.session_state.get("map_ver", 0) + 1
            st.rerun()
    with c2:
        if st.button(t("map_clear"), disabled=sel is None, use_container_width=True):
            st.session_state["place_sel"] = None
            st.session_state["map_ver"] = st.session_state.get("map_ver", 0) + 1
            st.rerun()
    if sel:
        st.success(f"📍 **{_label(sel)}**")
    return sel

# ============================================
# 💄 CSS
# ============================================
def css():
    rtl = st.session_state.lang == "ar"
    dir_ = "rtl" if rtl else "ltr"
    align = "right" if rtl else "left"
    side = "right" if rtl else "left"
    side2 = "left" if rtl else "right"
    return f"""
<style>
 @import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700&display=swap');
 * {{font-family:'Cairo',sans-serif;}}
 html,body,[data-testid="stAppViewContainer"],[data-testid="stSidebar"],.block-container {{
   direction:{dir_};text-align:{align};}}
 [data-testid="stAppViewContainer"] {{background:{BG};}}
 header[data-testid="stHeader"] {{display:none;}}
 .block-container {{padding-top:7rem;}}
 .st-key-topbar {{position:fixed;top:0;left:0;right:0;z-index:1000;background:{PRIMARY};
   padding:.7rem 2rem;color:#fff;box-shadow:0 2px 8px rgba(0,0,0,.25);}}
 .st-key-topbar * {{color:#fff;}}
 .brand {{font-size:2rem;font-weight:800;letter-spacing:1px;}}
 .brand-txt b {{font-size:1.05rem;}} .brand-txt span {{font-size:.8rem;opacity:.95;}}
 .st-key-topbar [data-testid="stSelectbox"] label {{display:none;}}
 .st-key-topbar [data-baseweb="select"] > div {{
   background:#e8e8e8 !important;color:#000 !important;
   border:2px solid #ccc !important;border-radius:8px;min-height:38px;
   font-weight:700 !important;font-size:1rem !important;}}
 .st-key-topbar [data-baseweb="select"] span {{color:#000 !important;font-weight:700 !important;}}
 .st-key-topbar [data-baseweb="select"] svg {{fill:#000 !important;}}
 [data-baseweb="menu"] {{background:#e8e8e8 !important;border:2px solid #ccc !important;border-radius:8px;}}
 [data-baseweb="menu"] [data-baseweb="option"] {{color:#000 !important;background:#e8e8e8 !important;font-weight:700 !important;}}
 [data-baseweb="menu"] [data-baseweb="option"]:hover {{background:#d0d0d0 !important;}}
 [data-baseweb="menu"] span {{color:#000 !important;font-weight:700 !important;}}
 [data-testid="stSidebar"] {{background:{BG};border-{side}:1px solid #e3e9f5;
   top:4.4rem;height:calc(100vh - 4.4rem);}}
 [data-testid="stSidebarNavLink"] {{border-radius:8px;padding:.7rem 1rem;font-weight:600;margin-bottom:6px;}}
 [data-testid="stSidebarNavLink"][aria-current="page"] {{background:{PRIMARY};border-{side2}:5px solid {SECONDARY};}}
 [data-testid="stSidebarNavLink"][aria-current="page"] span {{color:#fff !important;}}
 .stButton > button,.stFormSubmitButton > button {{
   background:{SECONDARY} !important;border-color:{SECONDARY} !important;
   color:#fff !important;font-weight:700;border-radius:8px;transition:all .2s;}}
 .stButton > button:hover,.stFormSubmitButton > button:hover {{background:{SECONDARY_DARK} !important;transform:translateY(-1px);}}
 .stButton button[kind="tertiary"] {{background:transparent !important;color:{PRIMARY} !important;border:none;}}
 h1 {{color:{PRIMARY} !important;}}
 h2,h3 {{color:{SECONDARY};}}
 .alert {{border-{side}:5px solid #c0392b;background:#fdecea;padding:12px 16px;
   border-radius:6px;margin:8px 0;color:#611a15;font-weight:600;}}
 .demo {{background:#fff4e5;border:1px solid #ffb74d;padding:6px 12px;border-radius:8px;
   font-size:.85rem;color:#5d4037;margin-top:16px;}}
 .lbl {{font-weight:700;font-size:.85rem;margin-top:.5rem;color:{PRIMARY};}}
 .val {{font-size:.9rem;color:#333;}}
 .stepper {{display:flex;justify-content:space-between;margin:16px 0;position:relative;}}
 .stepper::before {{content:'';position:absolute;top:15px;left:10%;right:10%;height:3px;background:#e0e4ea;z-index:0;}}
 .stepper div {{text-align:center;font-size:.78rem;flex:1;position:relative;z-index:1;}}
 .stepper i {{display:flex;width:32px;height:32px;border-radius:50%;margin:0 auto 5px;
   align-items:center;justify-content:center;font-style:normal;font-weight:700;
   border:2.5px solid {PRIMARY};background:#fff;color:{PRIMARY};}}
 .stepper .on i {{background:{PRIMARY};color:#fff;}}
 .pill {{display:inline-block;padding:2px 12px;border-radius:12px;color:#fff;font-weight:600;font-size:.85rem;}}
 .chip {{display:inline-block;padding:3px 14px;border-radius:14px;font-weight:600;font-size:.82rem;}}
</style>
"""
st.markdown(css(), unsafe_allow_html=True)

CHIP = {"New": ("#e3f0ff", "#1a5fb4"), "Sent to Responsible": ("#dbe9ff", "#d35400"),
        "In Progress": ("#ffe9d6", "#c25e00"), "Done": ("#dff5e3", "#1e7a34"),
        "Closed": ("#e6e8ec", "#444"), "Returned": ("#fde2e1", "#b3261e")}
LEVEL_COLOR = {"Low": "#2e8b57", "Medium": "#e0a800", "High": "#e8710a", "Critical": "#c62828"}
STEP = {"New": 1, "Returned": 1, "Sent to Responsible": 2, "In Progress": 3, "Done": 3, "Closed": 4}

def chip(s):
    bg, fg = CHIP.get(s, ("#eee", "#333"))
    return f'<span class="chip" style="background:{bg};color:{fg}">{v(s)}</span>'

def pill(l):
    return f'<span class="pill" style="background:{LEVEL_COLOR.get(l, "#777")}">{v(l)}</span>'

def stepper(s):
    n = STEP.get(s, 1)
    names = [t("step1"), t("step2"), t("step3"), t("step4")]
    is_rtl = st.session_state.lang == "ar"
    items = range(3, -1, -1) if is_rtl else range(4)
    return '<div class="stepper">' + "".join(
        f'<div class="{"on" if i+1<=n else ""}"><i>{i+1}</i>{names[i]}</div>' for i in items) + "</div>"

# ============================================
# 📊 البيانات
# ============================================
@st.cache_data
def load_reports():
    if os.path.exists(CSV_PATH):
        df = pd.read_csv(CSV_PATH)
        df.columns = [c.strip() for c in df.columns]
        return df
    return pd.DataFrame({
        "ID": [f"RPT-DEMO-{i:03d}" for i in range(1, 21)],
        "Title": ["Strong fumes in the lab", "Fire extinguisher missing", "Exposed wires",
                  "Storage room messy", "Wires hanging from ceiling", "Lathe machine broken",
                  "Emergency exit blocked", "Chemical spill in lab", "Smoke detector not working",
                  "Broken tile on walkway", "Poor lighting in stairs", "Wet floor after AC leak",
                  "Cables on floor", "Chemical spill on bench", "Gas smell near storage",
                  "Overloaded socket", "AC not working", "Wet floor in corridor",
                  "Rust on equipment", "Waste bin overflowing"],
        "Risk Type": ["Chemical Hazard", "Fire Hazard", "Electrical Hazard", "Poor Housekeeping",
                      "Electrical Hazard", "Equipment Damage", "Fire Hazard", "Chemical Hazard",
                      "Fire Hazard", "Physical Hazard", "Physical Hazard", "Physical Hazard",
                      "Poor Housekeeping", "Chemical Hazard", "Fire Hazard", "Electrical Hazard",
                      "Physical Hazard", "Physical Hazard", "Equipment Damage", "Poor Housekeeping"],
        "Location": ["Business Studies", "Civil Engineering", "IT Building", "Administration",
                     "IT Building", "Career Guidance", "Multi-Purpose", "Administration",
                     "Mechanical Workshop", "Chemical Eng.", "Administration", "Library",
                     "Multi-Purpose", "Administration", "Career Guidance", "Library",
                     "Library", "Electrical Eng.", "IT Building", "Administration"],
        "Reported By": ["Visitor"] * 20,
        "Date": [f"{i} Dec 2026" for i in range(20, 0, -1)],
        "Status": ["Done", "New", "Sent to Responsible", "New", "New", "New", "Done", "Closed",
                   "In Progress", "New", "Done", "Closed", "Sent to Responsible", "Sent to Responsible",
                   "Done", "New", "Done", "New", "Closed", "Closed"]
    })

def get_all_reports():
    df = load_reports()
    extra = st.session_state["_new_reports"]
    if extra:
        df = pd.concat([df, pd.DataFrame(extra)], ignore_index=True)
    if st.session_state["_status"]:
        df = df.copy()
        df["Status"] = df.apply(lambda r: st.session_state["_status"].get(r["ID"], r["Status"]), axis=1)
    return df

def set_status(rid, s):
    st.session_state["_status"][rid] = s

# ============================================
# 👥 المستخدمون
# ============================================
USERS_DB = {
    "user1": {"password": "user123", "role": "user", "name": "Ahmed Al Balushi"},
    "admin": {"password": "admin123", "role": "admin", "name": "Demo Admin"},
    "elec": {"password": "resp123", "role": "responsible", "name": "Demo Electrical Officer", "dept": "Facilities - Electrical"},
    "hse": {"password": "resp123", "role": "responsible", "name": "Demo HSE Officer", "dept": "Health & Safety Office"},
    "maint": {"password": "resp123", "role": "responsible", "name": "Demo Maintenance Officer", "dept": "Facilities & Maintenance"},
    "equip": {"password": "resp123", "role": "responsible", "name": "Demo Equipment Officer", "dept": "Equipment Maintenance"},
}
DEPT_RISKS = {
    "elec": ["Electrical Hazard"],
    "hse": ["Chemical Hazard", "Fire Hazard"],
    "maint": ["Poor Housekeeping", "Physical Hazard"],
    "equip": ["Equipment Damage"],
}

# ============================================
# 🖼️ الشريط العلوي
# ============================================
def topbar():
    with st.container(key="topbar"):
        c1, c2, c3, c4 = st.columns([5, 1.6, 2.2, 1], vertical_alignment="center")
        with c1:
            st.markdown(f'<span class="brand">UTAS</span> <span class="brand-txt">'
                        f'<b>{t("sys_name")}</b><br><span>{t("org")}</span></span>', unsafe_allow_html=True)
        with c2:
            pick = st.selectbox("lang", ["EN", "ع"],
                                index=0 if st.session_state.lang == "en" else 1,
                                label_visibility="collapsed", key="lang_sel")
            newl = "ar" if pick == "ع" else "en"
            if newl != st.session_state.lang:
                st.session_state.lang = newl
                st.rerun()
        with c3:
            if st.session_state.logged:
                st.markdown(f"**{st.session_state.get('name', 'User')}**")
            elif st.session_state.get("guest"):
                st.markdown(f"**{v('Visitor')}**")
        with c4:
            if st.session_state.logged or st.session_state.get("guest"):
                if st.button(t("logout"), key="logout"):
                    st.session_state.logged = False
                    st.session_state["guest"] = False
                    st.rerun()

def demo_banner():
    st.markdown(f'<div class="demo">{t("demo_banner")}</div>', unsafe_allow_html=True)

def show_table(df, key):
    out = df.copy()
    for c in ["Risk Type", "Reported By", "Status"]:
        if c in out.columns:
            out[c] = out[c].map(v)
    ev = st.dataframe(out, hide_index=True, use_container_width=True,
                      on_select="rerun", selection_mode="single-row", key=key)
    st.caption(f"{t('showing')} {len(out)} {t('reports_word')}")
    idx = ev.selection.rows
    return out.iloc[idx[0]] if idx else None

def kv(label, val):
    st.markdown(f'<div class="lbl">{label}</div><div class="val">{val}</div>', unsafe_allow_html=True)

# ============================================
# 🔐 تسجيل الدخول
# ============================================
def page_login():
    topbar()
    c1, c2 = st.columns([1.1, 1], vertical_alignment="center")
    with c1:
        if os.path.exists(LOGO_PATH):
            st.image(LOGO_PATH, use_container_width=True)
        else:
            st.markdown(f"<h1 style='color:{SECONDARY}'>🏛️ {t('org')}</h1>", unsafe_allow_html=True)
    with c2:
        with st.container(border=True):
            st.subheader(t("login"))
            with st.form("login_form", border=False):
                un = st.text_input(t("username"), key="login_un")
                pw = st.text_input(t("password"), type="password", key="login_pw")
                role = st.selectbox(t("role"), ["user", "admin", "responsible"],
                                    format_func=lambda x: {"user": t("role_user"), "admin": t("role_admin"), "responsible": t("role_resp")}[x],
                                    key="login_role")
                go = st.form_submit_button(t("login_btn"), type="primary", use_container_width=True)
            if go:
                if un not in USERS_DB or USERS_DB[un]["password"] != pw:
                    st.error("⚠️ Invalid username or password")
                elif USERS_DB[un]["role"] != role:
                    real = {"user": t("role_user"), "admin": t("role_admin"), "responsible": t("role_resp")}[USERS_DB[un]["role"]]
                    sel = {"user": t("role_user"), "admin": t("role_admin"), "responsible": t("role_resp")}[role]
                    st.error(f"⚠️ Role mismatch! '{un}' is a **{real}**, not **{sel}**.")
                else:
                    st.session_state.logged = True
                    st.session_state.user = un
                    st.session_state.role = role
                    st.session_state.name = USERS_DB[un]["name"]
                    st.session_state.dept = USERS_DB[un].get("dept", "")
                    st.rerun()
            st.markdown("<br>", unsafe_allow_html=True)
            if st.button(t("forgot"), type="tertiary"):
                st.info(t("forgot_msg"))
            st.markdown("<br>", unsafe_allow_html=True)
            if st.button(t("visitor_btn"), use_container_width=True):
                st.session_state["guest"] = True
                st.rerun()
    st.caption(t("demo"))
    demo_banner()

# ============================================
# ⚠️ الإبلاغ
# ============================================
def page_report():
    topbar()
    st.title(t("report"))
    left, right = st.columns([3, 1])
    with left, st.container(border=True):
        st.markdown(f'<div class="alert">⚠️ {t("emergency")}</div>', unsafe_allow_html=True)
        building_num = campus_map_picker()
        building = PLACES[building_num][0] if building_num else "Not specified"
        with st.form("report_form"):
            title = st.text_input(t("risk_title"))
            rtype = st.selectbox(t("risk_type"), [None] + RISK_TYPES,
                                 format_func=lambda x: t("ai_suggest") if x is None else v(x))
            room = st.text_input(t("loc_dept"), value=building if building != "Not specified" else "")
            d1, d2 = st.columns(2)
            with d1:
                day = d1.date_input(t("date_time"), value=date.today())
            with d2:
                tm = d2.time_input("t", label_visibility="hidden")
            desc = st.text_area(t("risk_desc"), height=120)
            st.caption(t("privacy"))
            photo = st.file_uploader(t("attach"), type=["png", "jpg", "jpeg"])
            with st.expander(t("more_details")):
                c1, c2 = st.columns(2)
                c1.selectbox("Floor", ["Ground", "1", "2", "3", "Other"])
                c2.selectbox("Location type", ["Lab", "Classroom", "Corridor", "Office", "Workshop", "Other"])
                c1.selectbox("People exposed", ["Unknown", "1", "2-5", "6-20", "21-50", "50+"])
                c2.selectbox("Frequency", ["Unknown", "Rarely", "Occasionally", "Daily", "Continuously"])
                c1.selectbox("Injury?", ["No", "Yes", "Unknown"])
                c2.selectbox("Hazard active?", ["No", "Yes", "Unknown"])
                c1.selectbox("Urgency", ["Normal", "Urgent", "Immediate"])
                c2.selectbox("Existing controls?", ["Unknown", "Yes", "No"])
                c1.selectbox("Likelihood (1-5)", ["Not sure", 1, 2, 3, 4, 5])
                c2.selectbox("Severity (1-5)", ["Not sure", 1, 2, 3, 4, 5])
            b1, b2, _ = st.columns([1.2, 1, 3])
            ok = b1.form_submit_button(t("submit"), type="primary")
            b2.form_submit_button(t("cancel"))
        if ok:
            if not title.strip() or len(desc.strip()) < 15:
                st.error(t("need_fields"))
                return
            code = f"RPT-2026-{len(st.session_state['_new_reports']) + 100:04d}"
            reporter = st.session_state.get("name", "Visitor")
            st.session_state["_new_reports"].append({
                "ID": code, "Title": title.strip(),
                "Risk Type": rtype if rtype else "Physical Hazard",
                "Location": building if building != "Not specified" else (room or "Not specified"),
                "Reported By": reporter,
                "Date": day.strftime("%d %b %Y"), "Status": "New"})
            st.success(f"{t('success')} **{code}**")
    with right, st.container(border=True):
        st.subheader(t("recent"))
        df = get_all_reports()
        reporter = st.session_state.get("name", "Visitor")
        mine = df[df["Reported By"] == reporter].tail(5)
        if len(mine) == 0:
            st.info(t("no_reports"))
        else:
            for _, r in mine.iterrows():
                st.markdown(f"**{r['Title']}**<br>{chip(r['Status'])}", unsafe_allow_html=True)
                st.write("")
    demo_banner()

# ============================================
# 📋 تقاريري
# ============================================
def page_myreports():
    topbar()
    st.title(t("my_reports"))
    df = get_all_reports()
    user_name = st.session_state.get("name", "Visitor")
    mine = df[df["Reported By"] == user_name]
    if len(mine) == 0:
        st.info(t("no_reports"))
        return
    sel = show_table(mine, "myrep")
    if sel is not None:
        with st.container(border=True):
            st.subheader(sel["Title"])
            st.markdown(chip(sel["Status"]) + stepper(sel["Status"]), unsafe_allow_html=True)
            kv(t("risk_type"), v(sel["Risk Type"]))
            kv(t("loc_dept"), sel["Location"])
            kv(t("date_time"), sel["Date"])

# ============================================
# 🔍 تتبع
# ============================================
def page_track():
    topbar()
    st.title(t("track_title"))
    code = st.text_input(t("track_code"), placeholder="RPT-DEMO-001").strip().upper()
    if code:
        df = get_all_reports()
        r = df[df["ID"] == code]
        if len(r) == 0:
            st.warning(t("not_found"))
            return
        row = r.iloc[0]
        st.markdown(chip(row["Status"]), unsafe_allow_html=True)
        st.markdown(stepper(row["Status"]), unsafe_allow_html=True)
        st.write(f"**{row['Title']}**")
        st.write(v(row.get("Risk Type", "")))

# ============================================
# 📋 التقارير (Admin) - ⭐ مع AI ديناميكي
# ============================================
def page_reports():
    topbar()
    st.title(t("reports"))
    df = get_all_reports()
    c1, c2 = st.columns([1.25, 1.3])
    with c1, st.container(border=True):
        f1, f2 = st.columns(2)
        fs = f1.selectbox(t("filter_status"), [t("all")] + list(df["Status"].unique()), format_func=v)
        fc = f2.selectbox(t("filter_cat"), [t("all")] + RISK_TYPES, format_func=v)
        rows = df[(fs == t("all")) | (df["Status"] == fs)]
        rows = rows[(fc == t("all")) | (df["Risk Type"] == fc)]
        sel = show_table(rows, "adm_tbl") if len(rows) else None
        if len(rows) == 0:
            st.info(t("no_reports"))
    with c2, st.container(border=True):
        if sel is None:
            st.subheader(t("rep_details"))
            st.info(t("no_reports"))
        else:
            detail_admin(sel)
    demo_banner()

# ⭐ دالة detail_admin المعدّلة - AI يتغير تلقائياً حسب نوع الخطر
def detail_admin(r):
    rid = r["ID"]
    risk_type = r.get("Risk Type", "Physical Hazard")
    
    # الحصول على بيانات التصنيف من TAXONOMY
    taxonomy = TAXONOMY.get(risk_type, TAXONOMY["Physical Hazard"])
    category_code = taxonomy["code"]
    default_dept = taxonomy["dept"]
    subtypes = taxonomy["subtypes"]
    
    a, b = st.columns(2)
    with a:
        st.subheader(t("rep_details"))
        kv(t("risk_title"), r["Title"])
        kv(t("risk_type"), v(risk_type))
        kv(t("loc_dept"), r["Location"])
        kv(t("welcome"), v(r["Reported By"]))
        kv(t("date_time"), r["Date"])
        kv(t("status"), chip(r["Status"]))
    with b:
        st.subheader(t("img_prev"))
        if os.path.exists(MAP_PATH):
            st.image(MAP_PATH, use_container_width=True)
        else:
            st.caption(t("no_image"))
    
    # ⭐ قسم AI - يتغير تلقائياً حسب نوع الخطر
    with st.container(border=True):
        st.markdown(f"**🤖 {t('ai_suggest_h')}**")
        
        # عرض كود الفئة
        st.caption(f"**Category Code:** {category_code}")
        
        # اختيار الفئة (معبأ مسبقاً بنوع الخطر)
        selected_cat = st.selectbox(
            t("category"),
            RISK_TYPES,
            index=RISK_TYPES.index(risk_type) if risk_type in RISK_TYPES else 0,
            format_func=v,
            key=f"cat{rid}"
        )
        
        # ⭐ الأنواع الفرعية تتغير تلقائياً حسب الفئة المختارة
        selected_taxonomy = TAXONOMY.get(selected_cat, TAXONOMY["Physical Hazard"])
        selected_subtypes = selected_taxonomy["subtypes"]
        
        selected_sub = st.selectbox(
            t("subtype"),
            ["Not specified"] + selected_subtypes,
            index=0,
            key=f"sub{rid}"
        )
        
        # Sliders لـ Likelihood و Severity
        x1, x2 = st.columns(2)
        L = x1.slider("Likelihood (1-5)", 1, 5, 3, key=f"L{rid}")
        S = x2.slider("Severity (1-5)", 1, 5, 4, key=f"S{rid}")
        
        # حساب مستوى الخطر والأولوية
        score = L * S
        if score <= 4:
            lvl = "Low"
            priority = "P4"
        elif score <= 9:
            lvl = "Medium"
            priority = "P3"
        elif score <= 16:
            lvl = "High"
            priority = "P2"
        else:
            lvl = "Critical"
            priority = "P1"
        
        st.markdown(f"**{t('priority')}:** {pill(lvl)} **{priority}** · {t('score')} {score}", unsafe_allow_html=True)
        st.caption(t("synth_warn"))
    
    # ⭐ القسم المسؤول يتغير تلقائياً حسب الفئة المختارة
    depts = ["Health & Safety Office", "Facilities - Electrical", "Facilities & Maintenance", "Equipment Maintenance"]
    auto_dept_index = depts.index(default_dept) if default_dept in depts else 0
    
    st.selectbox(t("resp_dept"), depts, index=auto_dept_index, key=f"dep{rid}")
    
    # أزرار الاعتماد والإرجاع
    b1, b2 = st.columns(2)
    if b1.button(t("approve_send"), type="primary", key=f"ap{rid}", disabled=r["Status"] == "Closed"):
        set_status(rid, "Sent to Responsible")
        st.rerun()
    reason = st.text_input(t("return_note"), key=f"rn{rid}")
    if b2.button(t("return_user"), key=f"rt{rid}", disabled=r["Status"] == "Closed"):
        if not reason.strip():
            st.warning(t("need_reason"))
        else:
            set_status(rid, "Returned")
            st.rerun()
    
    # Stepper
    st.markdown(stepper(r["Status"]), unsafe_allow_html=True)
    st.subheader(t("final_dec"))
    rep = st.session_state["_replies"].get(rid)
    if rep:
        kv(t("your_response"), f"{rep['user']} {chip(rep['status'])}")
    else:
        st.caption(t("no_reply"))
    c1, c2 = st.columns(2)
    if c1.button(t("close_report"), key=f"cl{rid}", disabled=r["Status"] != "Done", type="primary"):
        set_status(rid, "Closed")
        st.rerun()
    if c2.button(t("more_action"), key=f"ma{rid}", disabled=r["Status"] not in ("Done", "In Progress")):
        if reason.strip():
            set_status(rid, "Sent to Responsible")
            st.rerun()
        else:
            st.warning(t("need_reason"))

# ============================================
# 👥 المستخدمون
# ============================================
def page_users():
    topbar()
    st.title(t("users"))
    if "_users" not in st.session_state:
        st.session_state["_users"] = pd.DataFrame([
            {"Name": u["name"], "Username": k, "Role": u["role"].capitalize(),
             "Responsible Department": u.get("dept", "-")} for k, u in USERS_DB.items()])
    ev = st.dataframe(st.session_state["_users"], hide_index=True, use_container_width=True,
                      on_select="rerun", selection_mode="single-row", key="utbl")
    if ev.selection.rows and st.button(t("del_user")):
        i = ev.selection.rows[0]
        if st.session_state["_users"].iloc[i]["Username"] != "admin":
            st.session_state["_users"] = st.session_state["_users"].drop(
                st.session_state["_users"].index[i]).reset_index(drop=True)
            st.rerun()
    with st.container(border=True):
        st.subheader(t("add_user"))
        with st.form("adduser", clear_on_submit=True):
            c1, c2 = st.columns(2)
            fn = c1.text_input(t("full_name"))
            un = c2.text_input(t("uname"))
            c1, c2, c3 = st.columns(3)
            pw = c1.text_input(t("password"), type="password")
            rl = c2.selectbox("Role", ["User", "Administrator", "Responsible Person"])
            dep = c3.selectbox(t("resp_dept"), ["-", "Facilities - Electrical", "Health & Safety Office",
                                                 "Facilities & Maintenance", "Equipment Maintenance"])
            go = st.form_submit_button(t("create"), type="primary")
        if go:
            if not (fn and un and pw):
                st.error(t("need_all"))
            else:
                st.session_state["_users"] = pd.concat([st.session_state["_users"],
                    pd.DataFrame([{"Name": fn, "Username": un, "Role": rl, "Responsible Department": dep}])],
                    ignore_index=True)
                st.success(t("created_ok"))
                st.rerun()
    demo_banner()

# ============================================
# ⚙️ الإعدادات
# ============================================
def page_settings():
    topbar()
    st.title(t("settings"))
    with st.container(border=True):
        st.subheader(t("ai_model"))
        st.info(t("ai_note"))
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Data", "synthetic")
        c2.metric("Rows", "1000")
        c3.metric("Macro-F1 (hold-out)", "1.00")
        c4.metric("Classes", "59")
        st.warning(t("synth_warn"))
        df = get_all_reports()
        st.metric("Verified rows", len(df[df["Status"] == "Closed"]))
        st.dataframe(df, use_container_width=True, hide_index=True)
        st.download_button(t("download"), df.to_csv(index=False).encode(), "risk_reports.csv")
        c1, c2 = st.columns(2)
        c1.button(t("train_verified"))
        c2.button(t("train_syn"))
    demo_banner()

# ============================================
# 📥 التقارير المُسندة
# ============================================
def page_assigned():
    topbar()
    st.title(t("assigned"))
    df = get_all_reports()
    user = st.session_state.get("user", "")
    allowed = DEPT_RISKS.get(user, [])
    mine = df[df["Risk Type"].isin(allowed)]
    tabs = st.tabs([t("tab_new"), t("tab_prog"), t("tab_done")])
    groups = [["Sent to Responsible"], ["In Progress"], ["Done"]]
    for ti, (tab, g) in enumerate(zip(tabs, groups)):
        with tab:
            rs = mine[mine["Status"].isin(g)]
            if len(rs) == 0:
                st.info(t("no_reports"))
                continue
            sel = show_table(rs, f"as{user}_{ti}")
            if sel is not None:
                respond(sel, user, editable=(g != ["Done"]), ti=ti)
    demo_banner()

def respond(r, user, editable, ti):
    rid = r["ID"]
    with st.container(border=True):
        st.subheader(t("assigned_title"))
        kv("ID", rid)
        kv(t("risk_title"), r["Title"])
        kv(t("risk_type"), v(r["Risk Type"]))
        kv(t("loc_dept"), r["Location"])
        kv(t("date_time"), r["Date"])
        if r["Status"] == "Returned":
            st.warning(f"↩️ {v('Returned')}")
    if not editable:
        return
    with st.container(border=True):
        st.subheader(t("your_response"))
        sol = st.text_area(t("solution"), height=100, key=f"sol_{user}_{ti}_{rid}")
        c1, c2, c3 = st.columns(3)
        stt = c1.radio(t("status"), ["In Progress", "Done"], horizontal=True, key=f"stt_{user}_{ti}_{rid}")
        c2.date_input(t("exp_date"), value=None, key=f"exp_{user}_{ti}_{rid}")
        c3.file_uploader(t("evidence"), type=["png", "jpg"], key=f"ev_{user}_{ti}_{rid}")
        if st.button(t("send_admin"), type="primary", key=f"send_{user}_{ti}_{rid}"):
            if not sol.strip():
                st.warning(t("need_sol"))
                return
            set_status(rid, stt)
            st.session_state["_replies"][rid] = {"user": user, "status": stt, "note": sol.strip()}
            st.success(t("sent_ok"))
            st.rerun()

# ============================================
# 📜 السجل
# ============================================
def page_history():
    topbar()
    st.title(t("history"))
    df = get_all_reports()
    user = st.session_state.get("user", "")
    allowed = DEPT_RISKS.get(user, [])
    mine = df[df["Risk Type"].isin(allowed) & df["Status"].isin(["Done", "Closed"])]
    if len(mine) == 0:
        st.info(t("no_reports"))
        return
    sel = show_table(mine, f"hist_{user}")
    if sel is not None:
        respond(sel, user, editable=False, ti=0)

# ============================================
# 🧭 التنقل
# ============================================
P = st.Page
u = st.session_state
if u.get("logged") and u.get("role") == "admin":
    pages = [P(page_reports, title=t("reports"), url_path="reports", default=True),
             P(page_users, title=t("users"), url_path="users"),
             P(page_settings, title=t("settings"), url_path="settings")]
elif u.get("logged") and u.get("role") == "responsible":
    pages = [P(page_assigned, title=t("assigned"), url_path="assigned", default=True),
             P(page_history, title=t("history"), url_path="history")]
elif u.get("logged"):
    pages = [P(page_report, title=t("report"), url_path="report", default=True),
             P(page_myreports, title=t("my_reports"), url_path="myreports")]
elif u.get("guest"):
    pages = [P(page_report, title=t("report"), url_path="report", default=True),
             P(page_track, title=t("track"), url_path="track")]
else:
    pages = [P(page_login, title=t("login"), url_path="login", default=True)]
st.navigation(pages).run()
