import streamlit as st
import pandas as pd
from html import escape
import plotly.graph_objects as go
import plotly.express as px

from modules.rule_lookup import get_rules
from modules.challan_calculator import calculate_challan
from modules.safety_score import calculate_safety_score
from modules.chatbot import chatbot_response
from modules.driver_profile import driver_category
from modules.risk_prediction import predict_risk
from modules.pdf_report import generate_pdf

st.set_page_config(
    page_title="DriveLegal AI",
    page_icon="🚦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ═══════════════════════════════════════════════════════════════════════
# CUSTOM STYLING & THEME
# ═══════════════════════════════════════════════════════════════════════

st.markdown("""
<style>
    /* Main Background & Theme */
    body {
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        min-height: 100vh;
        padding: 0;
    }
    
    .main-content {
        background-color: #f8f9fa;
        border-radius: 15px;
        padding: 30px;
        margin: 20px;
        box-shadow: 0 10px 40px rgba(0,0,0,0.1);
    }
    
    /* Header Styling */
    h1 {
        color: #1a1a2e;
        font-size: 2.8em;
        font-weight: 700;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
        margin-bottom: 10px;
    }
    
    h2 {
        color: #16213e;
        font-size: 2em;
        font-weight: 600;
        border-bottom: 3px solid #667eea;
        padding-bottom: 10px;
    }
    
    h3 {
        color: #0f3460;
        font-size: 1.5em;
        font-weight: 600;
    }
    
    /* Metric Cards */
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 25px;
        border-radius: 12px;
        box-shadow: 0 5px 20px rgba(102, 126, 234, 0.4);
        text-align: center;
        transition: transform 0.3s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
    }
    
    .metric-value {
        font-size: 2.5em;
        font-weight: 700;
        margin: 10px 0;
    }
    
    .metric-label {
        font-size: 0.95em;
        opacity: 0.95;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    /* Buttons */
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white !important;
        border: none;
        border-radius: 10px;
        padding: 12px 30px;
        font-weight: 600;
        font-size: 1em;
        transition: all 0.3s ease;
        box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(102, 126, 234, 0.6);
    }
    
    /* Input Fields */
    .stTextInput>div>div>input,
    .stSelectbox>div>div>select,
    .stMultiSelect>div>div>select {
        border: 2px solid #e0e0e0;
        border-radius: 8px;
        padding: 12px;
        font-size: 1em;
        transition: all 0.3s ease;
    }
    
    .stTextInput>div>div>input:focus,
    .stSelectbox>div>div>select:focus {
        border-color: #667eea;
        box-shadow: 0 0 10px rgba(102, 126, 234, 0.3);
    }
    
    /* Alerts */
    .stSuccess {
        background-color: #d4edda;
        border: 2px solid #28a745;
        border-radius: 10px;
        padding: 15px;
    }
    
    .stWarning {
        background-color: #fff3cd;
        border: 2px solid #ffc107;
        border-radius: 10px;
        padding: 15px;
    }
    
    .stError {
        background-color: #f8d7da;
        border: 2px solid #dc3545;
        border-radius: 10px;
        padding: 15px;
    }
    
    .stInfo {
        background-color: #d1ecf1;
        border: 2px solid #17a2b8;
        border-radius: 10px;
        padding: 15px;
    }
    
    /* Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #16213e 0%, #0f3460 100%);
    }
    
    [data-testid="stSidebar"] > div:first-child {
        padding-top: 20px;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
    }
    
    .stTabs [data-baseweb="tab"] {
        padding: 15px 25px;
        border-radius: 8px 8px 0 0;
        background-color: #e9ecef;
        color: #495057;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
    }
    
    /* Dataframe */
    .stDataFrame {
        border-radius: 10px;
        overflow: hidden;
        box-shadow: 0 5px 15px rgba(0,0,0,0.1);
    }
    
    /* Badge Style */
    .badge {
        display: inline-block;
        padding: 6px 12px;
        border-radius: 20px;
        font-weight: 600;
        font-size: 0.85em;
        margin: 5px;
    }
    
    .badge-success {
        background-color: #d4edda;
        color: #155724;
        border: 1px solid #c3e6cb;
    }
    
    .badge-warning {
        background-color: #fff3cd;
        color: #856404;
        border: 1px solid #ffeaa7;
    }
    
    .badge-danger {
        background-color: #f8d7da;
        color: #721c24;
        border: 1px solid #f5c6cb;
    }
    
    .badge-info {
        background-color: #d1ecf1;
        color: #0c5460;
        border: 1px solid #bee5eb;
    }
    
    /* Section Divider */
    .section-divider {
        height: 3px;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        margin: 30px 0;
        border-radius: 2px;
    }
</style>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════
# HEADER
# ═══════════════════════════════════════════════════════════════════════

st.markdown("""
<div style="text-align: center; padding: 40px 20px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); border-radius: 15px; margin-bottom: 30px; box-shadow: 0 10px 40px rgba(0,0,0,0.15);">
    <h1 style="color: white; font-size: 3em; margin: 0; text-shadow: 2px 2px 8px rgba(0,0,0,0.3);">🚦 DriveLegal AI</h1>
    <p style="color: rgba(255,255,255,0.95); font-size: 1.2em; margin-top: 10px; letter-spacing: 0.5px;">
        ⚖️ AI-Powered Traffic Law, Challan & Driver Safety Intelligence Platform 🚗
    </p>
    <p style="color: rgba(255,255,255,0.8); font-size: 0.95em; margin-top: 5px;">
        Your Smart Legal Companion for Safe & Compliant Driving
    </p>
</div>
""", unsafe_allow_html=True)

menu = st.sidebar.radio(
    "🗂️ NAVIGATION MENU",
    [
        "📊 Dashboard",
        "📖 Traffic Rules",
        "💰 Challan Calculator",
        "📈 Safety Analytics",
        "🤖 Legal Assistant"
    ],
    index=0
)

# ═══════════════════════════════════════════════════════════════════════
# DASHBOARD
# ═══════════════════════════════════════════════════════════════════════

if menu == "📊 Dashboard":

    st.markdown("<div class='section-divider'></div>", unsafe_allow_html=True)
    
    st.markdown("""
    <h2 style="text-align: center; margin-bottom: 40px;">
        📊 Welcome to Your Safety Dashboard
    </h2>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class='metric-card'>
            <div class='metric-label'>🌍 States & UTs Supported</div>
            <div class='metric-value'>36</div>
            <div style='font-size: 0.85em; opacity: 0.9;'>All of India</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class='metric-card'>
            <div class='metric-label'>⚠️ Tracked Violations</div>
            <div class='metric-value'>14</div>
            <div style='font-size: 0.85em; opacity: 0.9;'>Traffic Law Categories</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class='metric-card'>
            <div class='metric-label'>🔧 Active Modules</div>
            <div class='metric-value'>6</div>
            <div style='font-size: 0.85em; opacity: 0.9;'>Integrated Services</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<div class='section-divider'></div>", unsafe_allow_html=True)
    
    st.markdown("### 🎯 Key Features")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ✅ **Real-Time Challan Calculation**
        - Instant fine estimation for traffic violations
        - Based on latest Motor Vehicle Act regulations
        
        ✅ **Safety Score Analysis**
        - Personalized driver safety assessment
        - Risk prediction & improvement recommendations
        """)
    
    with col2:
        st.markdown("""
        ✅ **AI Legal Assistant**
        - 24/7 traffic law guidance
        - Specific section citations from Motor Vehicle Act
        
        ✅ **PDF Report Generation**
        - Professional compliance documentation
        - Download & share your safety analysis
        """)
    
    st.markdown("<div class='section-divider'></div>", unsafe_allow_html=True)
    
    st.markdown("### 📋 Quick Stats")
    
    stats_col1, stats_col2, stats_col3 = st.columns(3)
    
    with stats_col1:
        st.info("🚦 **Traffic Signal Rules** - Explore violation guidelines and penalties")
    
    with stats_col2:
        st.warning("💡 **Safety Tips** - Maintain your safety score & avoid legal troubles")
    
    with stats_col3:
        st.success("🏆 **Compliance Status** - Track your driving compliance score")

# ═══════════════════════════════════════════════════════════════════════
# TRAFFIC RULES
# ═══════════════════════════════════════════════════════════════════════

elif menu == "📖 Traffic Rules":

    st.markdown("<div class='section-divider'></div>", unsafe_allow_html=True)
    
    st.markdown("""
    <h2 style="margin-bottom: 30px;">
        📖 Traffic Rules & Regulations Lookup
    </h2>
    <p style="color: #666; margin-bottom: 20px;">
        View comprehensive traffic rules, Motor Vehicle Act sections, and fine amounts for your state
    </p>
    """, unsafe_allow_html=True)

    # State Selection
    state = st.selectbox(
        "🏛️ Select Your State",
        [
            "Andhra Pradesh",
            "Arunachal Pradesh",
            "Assam",
            "Bihar",
            "Chhattisgarh",
            "Delhi",
            "Goa",
            "Gujarat",
            "Haryana",
            "Himachal Pradesh",
            "Jharkhand",
            "Karnataka",
            "Kerala",
            "Madhya Pradesh",
            "Maharashtra",
            "Manipur",
            "Meghalaya",
            "Mizoram",
            "Nagaland",
            "Odisha",
            "Punjab",
            "Rajasthan",
            "Sikkim",
            "Tamil Nadu",
            "Telangana",
            "Tripura",
            "Uttar Pradesh",
            "Uttarakhand",
            "West Bengal",
            "Chandigarh",
            "Puducherry",
            "Andaman and Nicobar Islands",
            "Lakshadweep",
            "Ladakh",
            "Dadra and Nagar Haveli and Daman and Diu"
        ],
        help="Choose your state/UT to view applicable traffic rules and fines"
    )
    
    rules = get_rules(state)

    st.markdown(f"### 📍 Traffic Rules for **{state}**")
    st.markdown(f"*Total Traffic Rules Available: **{len(rules)}***\n")

    # Search input (placed before detailed display)
    search = st.text_input(
        "🔎 Search for specific rules...",
        placeholder="e.g., helmet, seatbelt, drunk driving, mobile",
        help="Type any keyword to find relevant traffic rules and fines"
    )

    # When the user searches, show only matching results (better UX)
    if search:
        found_rules = []
        for violation_name, rule_data in (rules or {}).items():
            # Safely build searchable text across fields
            rule_text = (
                f"{violation_name} {rule_data.get('rule', '')} "
                f"{rule_data.get('section', '')} {rule_data.get('fine', '')} {rule_data.get('imprisonment', '')}"
            ).lower()

            if search.lower() in rule_text:
                found_rules.append((violation_name, rule_data))

        if found_rules:
            st.markdown(f"### ✅ Found {len(found_rules)} matching rule(s)")
            for violation_name, rule_data in found_rules:
                st.subheader(f"✓ {violation_name}")
                st.write(escape(rule_data.get('rule', 'N/A')))
                col_a, col_b, col_c = st.columns(3)
                col_a.markdown(f"**⚖️ Section**\n\n{escape(rule_data.get('section', 'N/A'))}")
                col_b.markdown(f"**💰 Fine**\n\n{escape(rule_data.get('fine', 'N/A'))}")
                col_c.markdown(f"**🚨 Imprisonment**\n\n{escape(rule_data.get('imprisonment', 'N/A'))}")
                st.markdown("---")
        else:
            st.error(f"❌ No rules found matching '{search}'. Try different keywords!")

    else:
        # If no search, show full list (with graceful handling when rules missing)
        if not rules:
            st.warning("⚠️ No traffic rules available for the selected state. Please contact admin or check data/traffic_rules.json")
        else:
            for idx, (violation_name, rule_data) in enumerate(rules.items(), 1):
                st.markdown(f"**#{idx} {violation_name}**")
                st.write(escape(rule_data.get('rule', 'N/A')))
                col_a, col_b, col_c = st.columns(3)
                col_a.markdown(f"**⚖️ Section**\n\n{escape(rule_data.get('section', 'N/A'))}")
                col_b.markdown(f"**💰 Fine**\n\n{escape(rule_data.get('fine', 'N/A'))}")
                col_c.markdown(f"**🚨 Imprisonment**\n\n{escape(rule_data.get('imprisonment', 'N/A'))}")
                st.markdown("---")

    st.markdown("<div class='section-divider'></div>", unsafe_allow_html=True)

    st.info("💡 **Tip:** All fines and penalties are based on the current Motor Vehicle Act (India) regulations. Fines may vary based on severity and repeat offenses.")

# ═══════════════════════════════════════════════════════════════════════
# CHALLAN CALCULATOR
# ═══════════════════════════════════════════════════════════════════════

elif menu == "💰 Challan Calculator":

    st.markdown("<div class='section-divider'></div>", unsafe_allow_html=True)
    
    st.markdown("""
    <h2 style="margin-bottom: 30px;">
        💰 Traffic Violation Fine Calculator
    </h2>
    <p style="color: #666; margin-bottom: 30px;">
        Select traffic violations to calculate total fine amount based on Motor Vehicle Act sections
    </p>
    """, unsafe_allow_html=True)

    violations = st.multiselect(
        "⚠️ Select Violations Committed",
        [
            "🪖 No Helmet",
            "🔒 No Seatbelt",
            "⚡ Overspeeding",
            "📱 Mobile While Driving",
            "🚨 Drunk Driving"
        ],
        help="Select all applicable violations to get accurate fine calculation"
    )

    col1, col2 = st.columns([1, 3])
    
    with col1:
        if st.button("🧮 Calculate Fine", use_container_width=True):
            if violations:
                # Clean violation names for calculation
                clean_violations = [v.split(" ", 1)[1] for v in violations]
                
                total, details = calculate_challan(clean_violations)

                st.markdown("""
                <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 30px; border-radius: 12px; text-align: center; margin: 20px 0;">
                    <p style="font-size: 0.95em; opacity: 0.9; margin: 0;">Total Fine Amount</p>
                    <h1 style="color: white; margin: 10px 0; font-size: 2.5em;">₹{}</h1>
                    <p style="font-size: 0.9em; opacity: 0.85; margin: 0;">Based on current MV Act regulations</p>
                </div>
                """.format(total), unsafe_allow_html=True)

                if len(details) > 0:
                    st.markdown("### 📋 Violation Breakdown")
                    
                    df = pd.DataFrame(details)
                    
                    # Create stylized dataframe display
                    st.dataframe(
                        df.style.format({'Fine': '₹{:,.0f}'}),
                        use_container_width=True,
                        height=300
                    )

                    # Visualization
                    st.markdown("### 📊 Fine Distribution Chart")
                    
                    fig = go.Figure(data=[
                        go.Bar(
                            x=df['Violation'],
                            y=df['Fine'],
                            marker=dict(
                                color=df['Fine'],
                                colorscale='Viridis',
                                showscale=True,
                                colorbar=dict(title="Fine (₹)")
                            ),
                            text=df['Fine'].apply(lambda x: f"₹{x:,.0f}"),
                            textposition='outside'
                        )
                    ])
                    
                    fig.update_layout(
                        title="Violation-wise Fine Distribution",
                        xaxis_title="Traffic Violations",
                        yaxis_title="Fine Amount (₹)",
                        height=400,
                        showlegend=False,
                        hovermode='x unified'
                    )
                    
                    st.plotly_chart(fig, use_container_width=True)
            else:
                st.warning("⚠️ Please select at least one violation to calculate fine!")

# ═══════════════════════════════════════════════════════════════════════
# SAFETY SCORE
# ═══════════════════════════════════════════════════════════════════════

elif menu == "📈 Safety Analytics":

    st.markdown("<div class='section-divider'></div>", unsafe_allow_html=True)
    
    st.markdown("""
    <h2 style="margin-bottom: 30px;">
        📈 Driver Safety Score Analysis
    </h2>
    <p style="color: #666; margin-bottom: 30px;">
        Analyze your driving safety profile and get actionable recommendations.
    </p>
    """, unsafe_allow_html=True)

    violations = st.multiselect(
        "⚠️ Select Your Driving Violations",
        [
            "🪖 No Helmet",
            "🔒 No Seatbelt",
            "⚡ Overspeeding",
            "📱 Mobile While Driving",
            "🚨 Drunk Driving"
        ],
        help="Select violations from your driving record for analysis"
    )

    if st.button("📊 Generate Report", use_container_width=True):
        if not violations:
            st.warning("⚠️ Please select at least one violation for safety analysis!")
        else:
            clean_violations = [v.split(" ", 1)[1] for v in violations]
            score, level = calculate_safety_score(clean_violations)
            category = driver_category(score)
            risk = predict_risk(score)

            if score >= 85:
                label = "Excellent"
                rec = "Keep up the excellent driving habits and stay consistent."
            elif score >= 70:
                label = "Good"
                rec = "You're doing well. Focus on reducing the remaining risky behaviors."
            elif score >= 55:
                label = "Fair"
                rec = "Improve your speed control and avoid distractions to raise your score."
            elif score >= 40:
                label = "At Risk"
                rec = "Act now to reduce hazardous driving and prevent penalties."
            else:
                label = "Critical"
                rec = "Immediate corrective action is required to improve driver safety."

            st.markdown("### 📋 Summary")
            st.write(f"**Safety Score:** {score} / 100")
            st.write(f"**Driver Tier:** {category}")
            st.write(f"**Risk Level:** {risk}")
            st.write(f"**Performance Label:** {label}")

            gauge_fig = go.Figure(go.Indicator(
                mode="gauge+number",
                value=score,
                domain={'x': [0, 1], 'y': [0, 1]},
                gauge={
                    'axis': {'range': [0, 100]},
                    'bar': {'color': "#667eea"},
                    'steps': [
                        {'range': [0, 40], 'color': "#fee2e2"},
                        {'range': [40, 70], 'color': "#fde68a"},
                        {'range': [70, 100], 'color': "#d1fae5"}
                    ]
                }
            ))
            gauge_fig.update_layout(height=360, margin=dict(l=20,r=20,t=30,b=20), paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(gauge_fig, use_container_width=True)

            st.markdown("### 🔧 Recommendation")
            st.write(rec)

            st.markdown("<div class='section-divider'></div>", unsafe_allow_html=True)

            st.markdown("### 📈 Violation Breakdown")
            st.write("The selected violations influence your score and risk classification.")

            breakdown = pd.DataFrame({
                'Violation': [v.split(" ", 1)[1] for v in violations],
                'Impact': [20, 15, 30, 25, 40][:len(violations)]
            })
            st.dataframe(breakdown, use_container_width=True)

            fig = go.Figure(data=[
                go.Bar(
                    x=breakdown['Violation'],
                    y=breakdown['Impact'],
                    marker_color='rgb(102, 126, 234)'
                )
            ])
            fig.update_layout(
                title='Violation Impact on Safety Score',
                xaxis_title='Violation',
                yaxis_title='Impact (%)',
                height=360,
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)'
            )
            st.plotly_chart(fig, use_container_width=True)

            st.markdown("<div class='section-divider'></div>", unsafe_allow_html=True)
            st.markdown("### 📄 Generate & Download Report")

            pdf_file = generate_pdf(score, category, risk)
            with open(pdf_file, "rb") as file:
                st.download_button(
                    label="📥 Download PDF Report",
                    data=file,
                    file_name="DriveLegal_Safety_Report.pdf",
                    mime="application/pdf",
                    use_container_width=True
                )
            st.success("✅ Report generated successfully! Download your personalized safety analysis.")

# ═══════════════════════════════════════════════════════════════════════
# LEGAL ASSISTANT
# ═══════════════════════════════════════════════════════════════════════

elif menu == "🤖 Legal Assistant":

    st.markdown("<div class='section-divider'></div>", unsafe_allow_html=True)
    
    st.markdown("""
    <h2 style="margin-bottom: 30px;">
        🤖 AI-Powered Legal Assistant
    </h2>
    <p style="color: #666; margin-bottom: 30px;">
        Ask any traffic law related question and get instant legal guidance based on Motor Vehicle Act sections
    </p>
    """, unsafe_allow_html=True)

    st.markdown("### 💬 Ask Your Question")
    
    question = st.text_area(
        "What traffic law question do you have?",
        placeholder="e.g., What is the fine for not wearing a helmet? Can I use my mobile while driving?",
        height=100,
        help="Ask any traffic or driving-related legal question"
    )

    col1, col2 = st.columns([1, 3])
    
    with col1:
        if st.button("🔍 Ask AI", use_container_width=True):
            if question:
                answer = chatbot_response(question)
                
                st.markdown("<div class='section-divider'></div>", unsafe_allow_html=True)
                
                st.markdown("### 📝 AI Legal Response")
                
                # Format response with background
                st.markdown(f"""
                <div style="background-color: #f8f9fa; border-left: 5px solid #667eea; padding: 20px; border-radius: 8px; margin: 20px 0;">
                    <pre style="color: #1a1a2e; font-family: 'Segoe UI', sans-serif; white-space: pre-wrap; word-wrap: break-word; margin: 0;">
{escape(answer)}
                    </pre>
                </div>
                """, unsafe_allow_html=True)
                
                st.success("✅ Response generated by DriveLegal AI Legal Assistant")
            else:
                st.warning("⚠️ Please enter your traffic law question!")

# ═══════════════════════════════════════════════════════════════════════
# FOOTER
# ═══════════════════════════════════════════════════════════════════════

st.markdown("""
<div style="margin-top: 50px; padding: 30px; text-align: center; border-top: 2px solid #e0e0e0; color: #666;">
    <p style="margin: 10px 0;">🚦 <strong>DriveLegal AI</strong> | Your Smart Traffic Law Companion 🚗</p>
    <p style="margin: 5px 0; font-size: 0.9em;">Stay safe, stay compliant, stay informed!</p>
    <p style="margin: 5px 0; font-size: 0.85em; opacity: 0.7;">Powered by AI | Based on Motor Vehicle Act of India</p>
</div>
""", unsafe_allow_html=True)