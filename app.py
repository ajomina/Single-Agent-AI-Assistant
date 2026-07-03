"""
Single-Agent AI Assistant Dashboard
Refined Professional Design • Subtle & Sophisticated
Advanced Agentic AI System with Semantic Search, Tool Integration & Report Generation
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import pandas as pd
import json
import random
from typing import Dict, List, Any
import io

# ============================================================================
# PAGE CONFIGURATION
# ============================================================================

st.set_page_config(
    page_title="AI Assistant | Enterprise Dashboard",
    layout="wide",
    page_icon="",
    initial_sidebar_state="expanded"
)

# ============================================================================
# REFINED PROFESSIONAL DESIGN SYSTEM
# ============================================================================

st.markdown("""
<style>
    /* ========== REFINED COLOR PALETTE ========== */
    :root {
        /* Professional Slate & Navy - Trustworthy & Corporate */
        --primary-900: #0f172a;    /* Deep charcoal */
        --primary-800: #1a2744;    /* Navy base */
        --primary-700: #2d3e5f;    /* Refined blue */
        --primary-600: #3d4f7a;    /* Soft slate */
        --primary-500: #4d5f8f;    /* Light slate */
        
        /* Subtle Accent - Refined Teal */
        --accent-600: #5a8a8a;     /* Muted teal */
        --accent-500: #6b9a9a;     /* Soft teal */
        --accent-400: #7fa9a9;     /* Light teal */
        
        /* Sophisticated Neutrals */
        --neutral-50: #f9fafb;     /* Off-white */
        --neutral-100: #f3f4f6;    /* Very light gray */
        --neutral-200: #e5e7eb;    /* Light gray */
        --neutral-300: #d1d5db;    /* Medium gray */
        --neutral-400: #9ca3af;    /* Gray */
        --neutral-500: #6b7280;    /* Dark gray */
        --neutral-600: #4b5563;    /* Darker gray */
        --neutral-700: #374151;    /* Very dark gray */
        --neutral-900: #111827;    /* Almost black */
        
        /* Semantic Colors - Subtle */
        --success-50: #f0fdf4;
        --success-600: #059669;
        --warning-50: #fffbeb;
        --warning-600: #b45309;
        --error-50: #fef2f2;
        --error-600: #991b1b;
        --info-50: #f0f9ff;
        --info-600: #0369a1;
    }
    
    /* ========== TYPOGRAPHY SYSTEM ========== */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Geist:wght@400;500;600;700&display=swap');
    
    * {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
    }
    
    h1, h2, h3, h4, h5, h6 {
        font-family: 'Geist', 'Inter', sans-serif;
        font-weight: 700;
        letter-spacing: -0.3px;
    }
    
    /* ========== MAIN CONTAINER ========== */
    .main {
        background: #ffffff;
        padding: 2rem;
        color: var(--neutral-700);
    }
    
    [data-testid="stAppViewContainer"] {
        background: #ffffff;
    }
    
    [data-testid="stSidebar"] {
        background: #ffffff;
        border-right: 1px solid var(--neutral-200);
        box-shadow: none;
    }
    
    /* ========== HERO SECTION ========== */
    .hero-section {
        background: linear-gradient(to right, #fafbfc, #ffffff);
        border: 1px solid var(--neutral-200);
        border-radius: 16px;
        padding: 3rem 2.5rem;
        margin-bottom: 2rem;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
        position: relative;
        overflow: hidden;
    }
    
    .hero-section::before {
        content: '';
        position: absolute;
        top: 0;
        right: 0;
        width: 500px;
        height: 100%;
        background: radial-gradient(ellipse at right center, rgba(106, 154, 154, 0.05) 0%, transparent 70%);
        pointer-events: none;
    }
    
    .hero-content {
        position: relative;
        z-index: 1;
    }
    
    .hero-title {
        font-size: 2.8rem;
        font-weight: 800;
        color: var(--primary-900);
        margin: 0 0 0.75rem 0;
        letter-spacing: -0.8px;
        line-height: 1.2;
    }
    
    .hero-subtitle {
        font-size: 1rem;
        color: var(--neutral-600);
        font-weight: 500;
        margin-bottom: 1.25rem;
        line-height: 1.6;
        max-width: 700px;
    }
    
    .hero-tags {
        display: flex;
        flex-wrap: wrap;
        gap: 0.5rem;
        margin-top: 1.25rem;
    }
    
    .hero-tag {
        background: white;
        border: 1px solid var(--neutral-200);
        padding: 0.45rem 0.9rem;
        border-radius: 8px;
        font-size: 0.75rem;
        font-weight: 600;
        color: var(--primary-700);
        transition: all 0.2s ease;
    }
    
    .hero-tag:hover {
        background: var(--neutral-50);
        border-color: var(--primary-700);
        box-shadow: 0 2px 6px rgba(61, 79, 122, 0.1);
    }
    
    /* ========== CARD SYSTEM ========== */
    .premium-card {
        background: #ffffff;
        border: 1px solid var(--neutral-200);
        border-radius: 12px;
        padding: 1.5rem;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.04);
        transition: all 0.3s ease;
    }
    
    .premium-card:hover {
        border-color: var(--primary-600);
        box-shadow: 0 4px 12px rgba(61, 79, 122, 0.08);
        transform: translateY(-2px);
    }
    
    /* ========== METRIC CARDS ========== */
    .metric-card {
        background: #ffffff;
        border: 1px solid var(--neutral-200);
        border-radius: 12px;
        padding: 1.75rem 1.25rem;
        text-align: center;
        transition: all 0.3s ease;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.04);
        position: relative;
        overflow: hidden;
    }
    
    .metric-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 2px;
        background: linear-gradient(90deg, var(--primary-700) 0%, var(--accent-500) 100%);
        opacity: 0;
        transition: opacity 0.3s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 16px rgba(61, 79, 122, 0.1);
        border-color: var(--primary-600);
    }
    
    .metric-card:hover::before {
        opacity: 1;
    }
    
    .metric-value {
        font-size: 2.2rem;
        font-weight: 800;
        color: var(--primary-900);
        margin: 0.25rem 0;
        letter-spacing: -0.3px;
    }
    
    .metric-label {
        font-size: 0.75rem;
        color: var(--neutral-600);
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    /* ========== TABS ========== */
    .stTabs [data-baseweb="tab-list"] {
        gap: 0;
        border-bottom: 1px solid var(--neutral-200);
        padding-bottom: 0;
        background: transparent;
    }
    
    .stTabs [data-baseweb="tab"] {
        padding: 0.9rem 1.5rem;
        border-radius: 0;
        background-color: transparent;
        color: var(--neutral-500);
        font-weight: 600;
        font-size: 0.9rem;
        transition: all 0.2s ease;
        border: none;
        border-bottom: 2px solid transparent;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        background-color: transparent;
        color: var(--primary-700);
    }
    
    .stTabs [aria-selected="true"] {
        color: var(--primary-900);
        border-bottom-color: var(--primary-700);
        background-color: transparent;
        font-weight: 700;
    }
    
    /* ========== INPUT STYLING ========== */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea {
        background-color: #ffffff;
        border: 1px solid var(--neutral-300);
        border-radius: 10px;
        color: var(--neutral-700);
        font-size: 0.9rem;
        padding: 0.8rem 1.1rem;
        transition: all 0.2s ease;
        font-family: 'Inter', sans-serif;
    }
    
    .stTextInput > div > div > input::placeholder {
        color: var(--neutral-400);
        font-weight: 500;
    }
    
    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: var(--primary-700);
        box-shadow: 0 0 0 3px rgba(61, 79, 122, 0.08);
        outline: none;
    }
    
    /* ========== BUTTON STYLING ========== */
    .stButton > button {
        background-color: var(--primary-700);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.8rem 1.5rem;
        font-weight: 700;
        font-size: 0.9rem;
        transition: all 0.2s ease;
        letter-spacing: 0.3px;
        box-shadow: 0 2px 4px rgba(61, 79, 122, 0.15);
        cursor: pointer;
        text-transform: none;
    }
    
    .stButton > button:hover {
        background-color: var(--primary-800);
        box-shadow: 0 4px 12px rgba(61, 79, 122, 0.2);
        transform: translateY(-1px);
    }
    
    .stButton > button:active {
        transform: translateY(0);
        box-shadow: 0 1px 2px rgba(61, 79, 122, 0.15);
    }
    
    /* ========== EXPANDER STYLING ========== */
    .stExpander {
        border: 1px solid var(--neutral-200);
        border-radius: 11px;
        background-color: #ffffff;
        margin-bottom: 0.75rem;
        overflow: hidden;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.04);
        transition: all 0.2s ease;
    }
    
    .stExpander:hover {
        border-color: var(--neutral-300);
        box-shadow: 0 2px 6px rgba(0, 0, 0, 0.06);
    }
    
    .streamlit-expanderContent {
        padding: 1.5rem;
        background-color: var(--neutral-50);
    }
    
    /* ========== INFO BOXES ========== */
    .info-box {
        border: 1px solid rgba(3, 105, 161, 0.2);
        border-radius: 11px;
        padding: 1.5rem;
        margin: 1rem 0;
        background: linear-gradient(to right, rgba(3, 105, 161, 0.03), transparent);
        position: relative;
        overflow: hidden;
    }
    
    .info-box::before {
        content: '';
        position: absolute;
        left: 0;
        top: 0;
        bottom: 0;
        width: 3px;
        background: var(--info-600);
    }
    
    .success-box {
        border: 1px solid rgba(5, 150, 105, 0.2);
        border-radius: 11px;
        padding: 1.5rem;
        margin: 1rem 0;
        background: linear-gradient(to right, rgba(5, 150, 105, 0.03), transparent);
        position: relative;
        overflow: hidden;
    }
    
    .success-box::before {
        content: '';
        position: absolute;
        left: 0;
        top: 0;
        bottom: 0;
        width: 3px;
        background: var(--success-600);
    }
    
    .info-box-title {
        color: var(--primary-900);
        font-weight: 700;
        font-size: 1rem;
        margin-bottom: 0.5rem;
        font-family: 'Geist', sans-serif;
    }
    
    .info-box-text {
        color: var(--neutral-600);
        font-size: 0.9rem;
        line-height: 1.7;
        font-weight: 500;
    }
    
    /* ========== SIDEBAR COMPONENTS ========== */
    .sidebar-section {
        background: var(--neutral-50);
        border: 1px solid var(--neutral-200);
        border-radius: 11px;
        padding: 1.1rem;
        margin-bottom: 0.9rem;
        box-shadow: 0 1px 2px rgba(0, 0, 0, 0.03);
    }
    
    .sidebar-section-title {
        color: var(--primary-900);
        font-weight: 700;
        font-size: 0.85rem;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-bottom: 0.9rem;
        display: flex;
        align-items: center;
        gap: 0.4rem;
    }
    
    .sidebar-footer {
        border-top: 1px solid var(--neutral-200);
        padding-top: 1.25rem;
        margin-top: 1.5rem;
        font-size: 0.75rem;
    }
    
    .footer-title {
        font-weight: 700;
        color: var(--primary-700);
        margin-bottom: 0.75rem;
        font-size: 0.8rem;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .footer-item {
        margin-bottom: 0.6rem;
        color: var(--neutral-600);
        font-weight: 500;
        font-size: 0.8rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    /* ========== STATUS BADGES ========== */
    .status-badge {
        display: inline-block;
        padding: 0.35rem 0.85rem;
        border-radius: 7px;
        font-size: 0.7rem;
        font-weight: 700;
        letter-spacing: 0.7px;
        text-transform: uppercase;
        transition: all 0.2s ease;
    }
    
    .status-success {
        background: rgba(5, 150, 105, 0.1);
        color: var(--success-600);
        border: 1px solid rgba(5, 150, 105, 0.2);
    }
    
    .status-pending {
        background: rgba(180, 83, 9, 0.1);
        color: var(--warning-600);
        border: 1px solid rgba(180, 83, 9, 0.2);
    }
    
    .status-error {
        background: rgba(153, 27, 27, 0.1);
        color: var(--error-600);
        border: 1px solid rgba(153, 27, 27, 0.2);
    }
    
    /* ========== TABLE STYLING ========== */
    .dataframe {
        border-collapse: collapse;
        width: 100%;
        border: 1px solid var(--neutral-200);
        border-radius: 10px;
        overflow: hidden;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.04);
    }
    
    .dataframe th {
        background: var(--neutral-100);
        color: var(--primary-900);
        font-weight: 700;
        padding: 1rem 1.1rem;
        text-align: left;
        border-bottom: 1px solid var(--neutral-200);
        font-size: 0.8rem;
        text-transform: uppercase;
        letter-spacing: 0.7px;
    }
    
    .dataframe td {
        padding: 0.95rem 1.1rem;
        border-bottom: 1px solid var(--neutral-100);
        font-size: 0.875rem;
        color: var(--neutral-600);
        font-weight: 500;
    }
    
    .dataframe tbody tr:last-child td {
        border-bottom: none;
    }
    
    .dataframe tbody tr:hover {
        background-color: var(--neutral-50);
    }
    
    /* ========== DIVIDER ========== */
    hr {
        border: none;
        height: 1px;
        background: linear-gradient(90deg, transparent, var(--neutral-200), transparent);
        margin: 2rem 0;
    }
    
    /* ========== SCROLLBAR ========== */
    ::-webkit-scrollbar {
        width: 8px;
        height: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: var(--neutral-100);
    }
    
    ::-webkit-scrollbar-thumb {
        background: var(--neutral-300);
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: var(--neutral-400);
    }
    
    /* ========== RESPONSIVE ========== */
    @media (max-width: 768px) {
        .hero-title {
            font-size: 1.8rem;
        }
        
        .hero-section {
            padding: 2rem 1.5rem;
        }
        
        .main {
            padding: 1.5rem;
        }
    }
</style>
""", unsafe_allow_html=True)

# ============================================================================
# SESSION STATE
# ============================================================================

if "query_history" not in st.session_state:
    st.session_state.query_history = []

if "reports_data" not in st.session_state:
    st.session_state.reports_data = []

if "documents_data" not in st.session_state:
    st.session_state.documents_data = []

if "execution_metrics" not in st.session_state:
    st.session_state.execution_metrics = {}

# ============================================================================
# MOCK DATA
# ============================================================================

def generate_mock_documents() -> List[Dict]:
    """Generate sample documents"""
    docs = [
        {
            "name": "leave_policy.txt",
            "size": "12.4 KB",
            "chunks": 3,
            "dimensions": 384,
            "content": "Leave Policy Documentation:\n• Annual Leave: 20 days\n• Sick Leave: 10 days\n• Maternity Leave: 180 days"
        },
        {
            "name": "employee_handbook.txt",
            "size": "45.8 KB",
            "chunks": 12,
            "dimensions": 384,
            "content": "Employee Handbook:\n• Code of Conduct\n• Benefits Overview\n• Professional Development\n• Health & Safety Guidelines"
        },
        {
            "name": "onboarding_sop.txt",
            "size": "28.3 KB",
            "chunks": 8,
            "dimensions": 384,
            "content": "Onboarding Standard Operating Procedure:\n• Week 1: Office Setup & Introduction\n• Week 2: Training & Systems\n• Week 3: Department Orientation"
        },
        {
            "name": "company_values.txt",
            "size": "9.5 KB",
            "chunks": 2,
            "dimensions": 384,
            "content": "Core Company Values:\n• Innovation & Creativity\n• Integrity & Trust\n• Collaboration & Teamwork\n• Excellence & Growth"
        },
        {
            "name": "hr_processes.txt",
            "size": "35.2 KB",
            "chunks": 10,
            "dimensions": 384,
            "content": "HR Processes and Procedures:\n• Recruitment & Onboarding\n• Performance Evaluation\n• Compensation & Benefits\n• Conflict Resolution"
        }
    ]
    return docs

def generate_mock_analytics() -> Dict:
    """Generate mock analytics data"""
    return {
        "tool_usage": {
            "Calculator": random.randint(50, 200),
            "Web Search": random.randint(100, 300),
            "Document Search": random.randint(200, 400),
            "Database Query": random.randint(80, 250),
            "API Integration": random.randint(30, 150)
        },
        "query_trend": [random.randint(20, 100) for _ in range(30)],
        "documents_retrieved": random.randint(100, 500),
        "reports_generated": random.randint(20, 80),
        "total_queries": random.randint(500, 2000),
        "vector_dimensions": 384,
        "embeddings_count": random.randint(1000, 5000)
    }

# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def render_hero_section():
    """Render premium hero section"""
    st.markdown("""
    <div class="hero-section">
        <div class="hero-content">
            <h1 class="hero-title">AI Assistant Platform</h1>
            <p class="hero-subtitle">Advanced reasoning engine with semantic search, intelligent tool selection, and comprehensive reporting. Purpose-built for enterprise intelligence.</p>
            <div class="hero-tags">
                <span class="hero-tag">🧠 Reasoning</span>
                <span class="hero-tag">🔍 Search</span>
                <span class="hero-tag">⚙️ Tools</span>
                <span class="hero-tag">📊 Reports</span>
                <span class="hero-tag">🔗 APIs</span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_metric_card(value: str, label: str):
    """Render metric card"""
    return f"""
    <div class="metric-card">
        <div class="metric-value">{value}</div>
        <div class="metric-label">{label}</div>
    </div>
    """

def render_status_badge(status: str) -> str:
    """Render status badge"""
    status_map = {
        "success": ("✓ Success", "status-success"),
        "pending": ("⏳ Processing", "status-pending"),
        "error": ("✗ Error", "status-error")
    }
    text, class_name = status_map.get(status, ("Unknown", "status-pending"))
    return f'<span class="status-badge {class_name}">{text}</span>'

# ============================================================================
# CHART FUNCTIONS
# ============================================================================

def create_tool_usage_chart(analytics_data: Dict) -> go.Figure:
    """Create pie chart for tool usage"""
    tools = list(analytics_data["tool_usage"].keys())
    values = list(analytics_data["tool_usage"].values())
    
    colors = ['#2d3e5f', '#5a8a8a', '#3d4f7a', '#6b7280', '#4d5f8f']
    
    fig = go.Figure(data=[go.Pie(
        labels=tools,
        values=values,
        marker=dict(
            colors=colors,
            line=dict(color='white', width=2)
        ),
        textinfo='label+percent',
        textfont=dict(color='#1f2937', size=11),
        hovertemplate='<b>%{label}</b><br>Usage: %{value}<br>%{percent}<extra></extra>'
    )])
    
    fig.update_layout(
        title=dict(
            text="<b>Tool Usage Distribution</b>",
            x=0.5,
            xanchor='center',
            font=dict(color='#1f2937', size=14)
        ),
        showlegend=True,
        height=380,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(family="Inter, sans-serif", color="#6b7280", size=11)
    )
    return fig

def create_tool_frequency_chart(analytics_data: Dict) -> go.Figure:
    """Create bar chart for tool frequency"""
    tools = list(analytics_data["tool_usage"].keys())
    values = list(analytics_data["tool_usage"].values())
    
    fig = go.Figure(data=[go.Bar(
        x=tools,
        y=values,
        marker=dict(
            color=values,
            colorscale=[[0, '#3d4f7a'], [1, '#5a8a8a']],
            line=dict(color='white', width=1),
            showscale=False
        ),
        hovertemplate='<b>%{x}</b><br>Frequency: %{y}<extra></extra>',
        text=values,
        textposition='outside',
        textfont=dict(color='#374151', size=11)
    )])
    
    fig.update_layout(
        title=dict(
            text="<b>Tool Frequency</b>",
            x=0.5,
            xanchor='center',
            font=dict(color='#1f2937', size=14)
        ),
        xaxis_title="<b>Tools</b>",
        yaxis_title="<b>Count</b>",
        height=380,
        hovermode='x unified',
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(family="Inter, sans-serif", color="#6b7280", size=10),
        xaxis=dict(showgrid=False),
        yaxis=dict(showgrid=True, gridwidth=1, gridcolor='#e5e7eb')
    )
    return fig

def create_query_trend_chart(trend_data: List[int]) -> go.Figure:
    """Create line chart for trends"""
    days = list(range(1, len(trend_data) + 1))
    
    fig = go.Figure(data=[go.Scatter(
        x=days,
        y=trend_data,
        mode='lines+markers',
        line=dict(color='#5a8a8a', width=3),
        marker=dict(
            size=6,
            color='#2d3e5f',
            line=dict(color='white', width=1.5)
        ),
        fill='tozeroy',
        fillcolor='rgba(90, 138, 138, 0.06)',
        hovertemplate='<b>Day %{x}</b><br>Queries: %{y}<extra></extra>'
    )])
    
    fig.update_layout(
        title=dict(
            text="<b>Query Trend (30 Days)</b>",
            x=0.5,
            xanchor='center',
            font=dict(color='#1f2937', size=14)
        ),
        xaxis_title="<b>Days</b>",
        yaxis_title="<b>Count</b>",
        height=380,
        hovermode='x unified',
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(family="Inter, sans-serif", color="#6b7280", size=10),
        xaxis=dict(showgrid=False),
        yaxis=dict(showgrid=True, gridwidth=1, gridcolor='#e5e7eb')
    )
    return fig

def create_reports_timeline_chart() -> go.Figure:
    """Create timeline for reports"""
    dates = pd.date_range(start='2024-01-01', periods=12, freq='M')
    reports = [random.randint(3, 15) for _ in range(12)]
    
    fig = go.Figure(data=[go.Bar(
        x=dates.strftime('%b'),
        y=reports,
        marker=dict(
            color=reports,
            colorscale=[[0, '#3d4f7a'], [1, '#5a8a8a']],
            line=dict(color='white', width=1)
        ),
        hovertemplate='<b>%{x}</b><br>Reports: %{y}<extra></extra>',
        text=reports,
        textposition='outside',
        textfont=dict(color='#374151', size=10)
    )])
    
    fig.update_layout(
        title=dict(
            text="<b>Reports Timeline</b>",
            x=0.5,
            xanchor='center',
            font=dict(color='#1f2937', size=14)
        ),
        xaxis_title="<b>Month</b>",
        yaxis_title="<b>Count</b>",
        height=380,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(family="Inter, sans-serif", color="#6b7280", size=10),
        xaxis=dict(showgrid=False),
        yaxis=dict(showgrid=True, gridwidth=1, gridcolor='#e5e7eb')
    )
    return fig

def create_documents_distribution_chart() -> go.Figure:
    """Create document distribution chart"""
    categories = ["HR", "Technical", "Finance", "Legal", "Ops"]
    counts = [random.randint(20, 80) for _ in range(5)]
    
    fig = go.Figure(data=[go.Bar(
        y=categories,
        x=counts,
        orientation='h',
        marker=dict(
            color=counts,
            colorscale=[[0, '#6b9a9a'], [1, '#2d3e5f']],
            line=dict(color='white', width=1)
        ),
        hovertemplate='<b>%{y}</b><br>Documents: %{x}<extra></extra>',
        text=counts,
        textposition='outside',
        textfont=dict(color='#374151', size=10)
    )])
    
    fig.update_layout(
        title=dict(
            text="<b>Documents by Category</b>",
            x=0.5,
            xanchor='center',
            font=dict(color='#1f2937', size=14)
        ),
        xaxis_title="<b>Count</b>",
        height=380,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(family="Inter, sans-serif", color="#6b7280", size=10),
        xaxis=dict(showgrid=True, gridwidth=1, gridcolor='#e5e7eb'),
        yaxis=dict(showgrid=False)
    )
    return fig

def create_query_categories_chart() -> go.Figure:
    """Create query categories chart"""
    categories = ["Information", "Analysis", "Action", "Report", "Explore"]
    frequencies = [random.randint(50, 300) for _ in range(5)]
    
    colors = ['#2d3e5f', '#3d4f7a', '#4d5f8f', '#5a8a8a', '#6b9a9a']
    
    fig = go.Figure(data=[go.Bar(
        x=categories,
        y=frequencies,
        marker=dict(
            color=colors,
            line=dict(color='white', width=1)
        ),
        text=frequencies,
        textposition='outside',
        textfont=dict(color='#374151', size=10),
        hovertemplate='<b>%{x}</b><br>Count: %{y}<extra></extra>'
    )])
    
    fig.update_layout(
        title=dict(
            text="<b>Query Categories</b>",
            x=0.5,
            xanchor='center',
            font=dict(color='#1f2937', size=14)
        ),
        xaxis_title="<b>Category</b>",
        yaxis_title="<b>Frequency</b>",
        height=380,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(family="Inter, sans-serif", color="#6b7280", size=10),
        xaxis=dict(showgrid=False),
        yaxis=dict(showgrid=True, gridwidth=1, gridcolor='#e5e7eb')
    )
    return fig

def create_search_frequency_chart() -> go.Figure:
    """Create search frequency chart"""
    hours = [f"{i:02d}:00" for i in range(24)]
    searches = [random.randint(5, 50) for _ in range(24)]
    
    fig = go.Figure(data=[go.Scatter(
        x=hours,
        y=searches,
        mode='lines+markers',
        line=dict(color='#5a8a8a', width=3),
        marker=dict(
            size=5,
            color='#3d4f7a',
            line=dict(color='white', width=1.5)
        ),
        fill='tozeroy',
        fillcolor='rgba(90, 138, 138, 0.06)',
        hovertemplate='<b>%{x}</b><br>Searches: %{y}<extra></extra>'
    )])
    
    fig.update_layout(
        title=dict(
            text="<b>Search Activity by Hour</b>",
            x=0.5,
            xanchor='center',
            font=dict(color='#1f2937', size=14)
        ),
        xaxis_title="<b>Hour</b>",
        yaxis_title="<b>Count</b>",
        height=380,
        hovermode='x unified',
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(family="Inter, sans-serif", color="#6b7280", size=9),
        xaxis=dict(showgrid=False),
        yaxis=dict(showgrid=True, gridwidth=1, gridcolor='#e5e7eb')
    )
    return fig

def create_top_tools_scatter() -> go.Figure:
    """Create tools efficiency scatter"""
    tools = ["Calculator", "Web Search", "Document", "Database", "API"]
    usage = [150, 280, 350, 200, 85]
    efficiency = [0.92, 0.88, 0.95, 0.87, 0.91]
    
    fig = go.Figure(data=[go.Scatter(
        x=usage,
        y=efficiency,
        mode='markers+text',
        marker=dict(
            size=[u//20 for u in usage],
            color=['#2d3e5f', '#3d4f7a', '#4d5f8f', '#5a8a8a', '#6b9a9a'],
            line=dict(color='white', width=1.5)
        ),
        text=tools,
        textposition='top center',
        textfont=dict(size=9, color='#374151'),
        hovertemplate='<b>%{text}</b><br>Usage: %{x}<br>Efficiency: %{y:.0%}<extra></extra>'
    )])
    
    fig.update_layout(
        title=dict(
            text="<b>Tools: Usage vs Efficiency</b>",
            x=0.5,
            xanchor='center',
            font=dict(color='#1f2937', size=14)
        ),
        xaxis_title="<b>Usage</b>",
        yaxis_title="<b>Efficiency</b>",
        height=380,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(family="Inter, sans-serif", color="#6b7280", size=10),
        xaxis=dict(showgrid=True, gridwidth=1, gridcolor='#e5e7eb'),
        yaxis=dict(showgrid=True, gridwidth=1, gridcolor='#e5e7eb')
    )
    return fig

def create_agent_statistics_chart() -> go.Figure:
    """Create agent statistics"""
    metrics = ["Queries", "Reports", "Tools", "Documents", "APIs"]
    values = [1250, 85, 450, 2300, 380]
    
    colors = ['#2d3e5f', '#3d4f7a', '#4d5f8f', '#5a8a8a', '#6b9a9a']
    
    fig = go.Figure(data=[go.Bar(
        y=metrics,
        x=values,
        orientation='h',
        marker=dict(
            color=colors,
            line=dict(color='white', width=1)
        ),
        text=values,
        textposition='outside',
        textfont=dict(color='#374151', size=11),
        hovertemplate='<b>%{y}</b><br>Count: %{x}<extra></extra>'
    )])
    
    fig.update_layout(
        title=dict(
            text="<b>Agent Statistics</b>",
            x=0.5,
            xanchor='center',
            font=dict(color='#1f2937', size=14)
        ),
        xaxis_title="<b>Count</b>",
        height=380,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(family="Inter, sans-serif", color="#6b7280", size=10),
        xaxis=dict(showgrid=True, gridwidth=1, gridcolor='#e5e7eb'),
        yaxis=dict(showgrid=False)
    )
    return fig

def create_sample_reports() -> List[Dict]:
    """Generate sample reports"""
    return [
        {
            "name": "Q4_2024_Analysis.csv",
            "date": "2024-12-15",
            "rows": 250,
            "size": "45.2 KB",
            "status": "completed"
        },
        {
            "name": "HR_Department_Report.csv",
            "date": "2024-12-10",
            "rows": 180,
            "size": "32.5 KB",
            "status": "completed"
        },
        {
            "name": "Query_Insights_Dec.csv",
            "date": "2024-12-05",
            "rows": 320,
            "size": "58.3 KB",
            "status": "completed"
        }
    ]

# ============================================================================
# SIDEBAR
# ============================================================================

st.sidebar.markdown("""
<div class="sidebar-section-title" style="padding: 0 0 0.8rem 0;">⚙️ Available Tools</div>
""", unsafe_allow_html=True)

tools_info = {
    "🔢 Calculator": "Mathematical operations",
    "🌐 Web Search": "Internet retrieval",
    "📄 Semantic Search": "Vector-based search",
    "🗄️ Database Query": "Data retrieval",
    "🔗 API Integration": "External services"
}

for tool, description in tools_info.items():
    st.sidebar.markdown(f"""
    <div style="background: var(--neutral-50); padding: 0.8rem; border-radius: 9px; 
    margin-bottom: 0.6rem; border: 1px solid var(--neutral-200);">
        <strong style="color: #2d3e5f;">{tool}</strong><br>
        <small style="color: #6b7280; font-size: 0.8rem;">{description}</small>
    </div>
    """, unsafe_allow_html=True)

st.sidebar.markdown("---")

st.sidebar.markdown("""
<div class="sidebar-section-title" style="padding: 0 0 0.8rem 0;">📈 Metrics</div>
""", unsafe_allow_html=True)

analytics = generate_mock_analytics()
docs = generate_mock_documents()

col1, col2 = st.sidebar.columns(2)
with col1:
    st.markdown(f"""
    <div style="background: var(--neutral-100); padding: 1rem; border-radius: 9px; 
    text-align: center; border: 1px solid var(--neutral-200);">
        <div style="color: #2d3e5f; font-size: 1.6rem; font-weight: 800;">{len(docs)}</div>
        <div style="color: #6b7280; font-size: 0.7rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.8px;">Documents</div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown(f"""
    <div style="background: var(--neutral-100); padding: 1rem; border-radius: 9px; 
    text-align: center; border: 1px solid var(--neutral-200); margin-top: 0.6rem;">
        <div style="color: #2d3e5f; font-size: 1.6rem; font-weight: 800;">{len(create_sample_reports())}</div>
        <div style="color: #6b7280; font-size: 0.7rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.8px;">Reports</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div style="background: var(--neutral-100); padding: 1rem; border-radius: 9px; 
    text-align: center; border: 1px solid var(--neutral-200);">
        <div style="color: #2d3e5f; font-size: 1.6rem; font-weight: 800;">{analytics['total_queries']}</div>
        <div style="color: #6b7280; font-size: 0.7rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.8px;">Queries</div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown(f"""
    <div style="background: var(--neutral-100); padding: 1rem; border-radius: 9px; 
    text-align: center; border: 1px solid var(--neutral-200); margin-top: 0.6rem;">
        <div style="color: #059669; font-size: 1.6rem; font-weight: 800;">94%</div>
        <div style="color: #6b7280; font-size: 0.7rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.8px;">Success</div>
    </div>
    """, unsafe_allow_html=True)

st.sidebar.markdown("---")

st.sidebar.markdown("""
<div class="sidebar-section-title" style="padding: 0 0 0.8rem 0;">🔐 System Status</div>
""", unsafe_allow_html=True)

status_cols = st.sidebar.columns(2)
with status_cols[0]:
    st.markdown("""
    <div style="background: rgba(5, 150, 105, 0.08); padding: 0.9rem; border-radius: 9px; 
    text-align: center; border: 1px solid rgba(5, 150, 105, 0.2);">
        <div style="color: #059669; font-weight: 700; font-size: 0.9rem;">✓ Ready</div>
        <div style="color: #6b7280; font-size: 0.7rem; margin-top: 0.3rem; text-transform: uppercase; font-weight: 600;">Vector DB</div>
    </div>
    """, unsafe_allow_html=True)

with status_cols[1]:
    st.markdown("""
    <div style="background: rgba(5, 150, 105, 0.08); padding: 0.9rem; border-radius: 9px; 
    text-align: center; border: 1px solid rgba(5, 150, 105, 0.2);">
        <div style="color: #059669; font-weight: 700; font-size: 0.9rem;">✓ Online</div>
        <div style="color: #6b7280; font-size: 0.7rem; margin-top: 0.3rem; text-transform: uppercase; font-weight: 600;">Database</div>
    </div>
    """, unsafe_allow_html=True)



# ============================================================================
# MAIN CONTENT
# ============================================================================

render_hero_section()

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Assistant",
    "Analytics",
    "Reports",
    "Documents",
    "System"
])

# ============================================================================
# TAB 1: ASSISTANT
# ============================================================================

with tab1:
    st.markdown("### Query Interface")
    
    col1, col2 = st.columns([5, 1])
    with col1:
        query = st.text_input(
            "Ask the assistant...",
            placeholder="What are the leave policies for 2024?",
            label_visibility="collapsed"
        )
    
    with col2:
        run_button = st.button("Execute", use_container_width=True)
    
    if run_button and query:
        with st.spinner("Processing your query..."):
            import time
            time.sleep(2)
            
            agent_response = {
                "tool": "Semantic Search",
                "plan": [
                    "Parse and understand intent",
                    "Search embeddings",
                    "Retrieve documents",
                    "Synthesize answer"
                ],
                "reasoning": "Your query focuses on leave policies. I'll search company documentation to find relevant information and provide a comprehensive answer.",
                "summary": "Found 3 relevant documents. Annual leave: 20 days/year. Sick leave: 10 days. Maternity leave: 180 days.",
                "answer": "Based on official company documentation:\n\n• Annual Leave: 20 days per calendar year\n• Sick Leave: 10 days per year\n• Maternity Leave: 180 days\n• Submission: Required 2 weeks in advance",
                "report": "/reports/leave_policy_query_2024.csv"
            }
            
            st.markdown("### Response")
            st.info(agent_response["answer"])
            
            st.markdown("---")
            
            st.markdown("### Summary")
            st.markdown(f"""
            <div class="success-box">
                <div class="info-box-title">✓ Query Resolved</div>
                <div class="info-box-text">{agent_response['summary']}</div>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("---")
            
            st.markdown("### Execution Metrics")
            metric_cols = st.columns(4)
            
            with metric_cols[0]:
                st.markdown(render_metric_card("Semantic", "Tool"), unsafe_allow_html=True)
            with metric_cols[1]:
                st.markdown(render_metric_card("4", "Steps"), unsafe_allow_html=True)
            with metric_cols[2]:
                st.markdown(render_metric_card("3", "Documents"), unsafe_allow_html=True)
            with metric_cols[3]:
                st.markdown("""
                <div class="metric-card" style="display: flex; flex-direction: column; justify-content: center; align-items: center; height: 100%;">
                    <div style="font-size: 1.6rem; font-weight: 700; color: var(--success-600);">✓ Success</div>
                    <div class="metric-label" style="margin-top: 0.5rem;">Status</div>
                </div>
                """, unsafe_allow_html=True)
            
            st.markdown("---")
            
            st.markdown("### Retrieved Documents")
            
            sample_docs = [
                {"name": "leave_policy.txt", "score": 0.96, "preview": "Official leave policy documentation..."},
                {"name": "employee_handbook.txt", "score": 0.88, "preview": "Handbook with leave entitlements..."},
                {"name": "hr_processes.txt", "score": 0.76, "preview": "HR procedures for leave..."}
            ]
            
            for doc in sample_docs:
                with st.expander(f"📄 {doc['name']} ({doc['score']:.0%})"):
                    st.markdown(f"**Content:** {doc['preview']}")
                    st.caption(f"Score: {doc['score']:.3f}")
            
            st.markdown("---")
            
            st.markdown("### Execution Plan")
            for i, step in enumerate(agent_response["plan"], 1):
                st.markdown(f"""
                <div class="premium-card">
                    <strong style="color: #2d3e5f;">Step {i}:</strong> {step}
                </div>
                """, unsafe_allow_html=True)
            
            st.markdown("---")
            
            st.markdown("### Reasoning")
            st.markdown(f"""
            <div class="info-box">
                <div class="info-box-title">Agent Reasoning</div>
                <div class="info-box-text">{agent_response["reasoning"]}</div>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("---")
            
            st.markdown("### Generated Report")
            
            col_report1, col_report2 = st.columns([3, 1])
            with col_report1:
                st.markdown(f"""
                <div class="premium-card">
                    <strong style="color: #2d3e5f;">Report Path:</strong>
                    <div style="color: #6b7280; font-size: 0.9rem; margin-top: 0.5rem;">{agent_response['report']}</div>
                    <small style="color: #9ca3af; margin-top: 0.75rem; display: block;">Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</small>
                </div>
                """, unsafe_allow_html=True)
            
            with col_report2:
                st.markdown("**Export**")
                csv_data = "Query,Tool,Status,Time\n"
                csv_data += f"{query},Semantic,Success,{datetime.now()}"
                
                st.download_button(
                    label="Download CSV",
                    data=csv_data,
                    file_name=f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                    mime="text/csv"
                )

# ============================================================================
# TAB 2: ANALYTICS
# ============================================================================

with tab2:
    st.markdown("### Analytics Dashboard")
    
    analytics_data = generate_mock_analytics()
    
    col1, col2 = st.columns(2)
    with col1:
        st.plotly_chart(create_tool_usage_chart(analytics_data), use_container_width=True)
    with col2:
        st.plotly_chart(create_tool_frequency_chart(analytics_data), use_container_width=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.plotly_chart(create_query_trend_chart(analytics_data["query_trend"]), use_container_width=True)
    with col2:
        st.plotly_chart(create_reports_timeline_chart(), use_container_width=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.plotly_chart(create_documents_distribution_chart(), use_container_width=True)
    with col2:
        st.plotly_chart(create_search_frequency_chart(), use_container_width=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.plotly_chart(create_query_categories_chart(), use_container_width=True)
    with col2:
        st.plotly_chart(create_top_tools_scatter(), use_container_width=True)
    
    st.plotly_chart(create_agent_statistics_chart(), use_container_width=True)

# ============================================================================
# TAB 3: REPORTS
# ============================================================================

with tab3:
    st.markdown("### Reports Management")
    
    reports = create_sample_reports()
    
    stat_cols = st.columns(3)
    with stat_cols[0]:
        st.markdown(render_metric_card(str(len(reports)), "Total"), unsafe_allow_html=True)
    with stat_cols[1]:
        st.markdown(render_metric_card(f"{sum(r['rows'] for r in reports)}", "Records"), unsafe_allow_html=True)
    with stat_cols[2]:
        st.markdown(render_metric_card("135 KB", "Size"), unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("### Report Selection")
    
    report_selection = st.selectbox(
        "Choose a report",
        [r["name"] for r in reports],
        label_visibility="collapsed"
    )
    
    selected_report = next((r for r in reports if r["name"] == report_selection), None)
    
    if selected_report:
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.markdown(f"""
            <div class="premium-card">
                <strong style="color: #2d3e5f;">📄 {selected_report['name']}</strong><br><br>
                <small style="color: #6b7280;">
                    <strong>Generated:</strong> {selected_report['date']}<br>
                    <strong>Records:</strong> {selected_report['rows']}<br>
                    <strong>Size:</strong> {selected_report['size']}<br>
                    <strong>Status:</strong> <span style="color: var(--success-600); font-weight: 700;">✓ Success</span>
                </small>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("**Actions**")
            st.button("Download", use_container_width=True)
            st.button("Preview", use_container_width=True)
            st.button("Remove", use_container_width=True)
        
        st.markdown("---")
        
        st.markdown("### Preview")
        
        preview_data = pd.DataFrame({
            "Query": ["Leave Policy", "Benefits", "Onboarding"],
            "Category": ["HR", "HR", "Operations"],
            "Date": [selected_report['date']] * 3,
            "Records": [45, 38, 52]
        })
        
        st.dataframe(preview_data, use_container_width=True)

# ============================================================================
# TAB 4: DOCUMENTS
# ============================================================================

with tab4:
    st.markdown("### Document Management")
    
    documents = generate_mock_documents()
    
    stat_cols = st.columns(4)
    with stat_cols[0]:
        st.markdown(render_metric_card(str(len(documents)), "Docs"), unsafe_allow_html=True)
    with stat_cols[1]:
        total_chunks = sum(int(d["chunks"]) for d in documents)
        st.markdown(render_metric_card(str(total_chunks), "Chunks"), unsafe_allow_html=True)
    with stat_cols[2]:
        st.markdown(render_metric_card("384", "Dimensions"), unsafe_allow_html=True)
    with stat_cols[3]:
        st.markdown(render_metric_card("FAISS", "Engine"), unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("### Search")
    search_query = st.text_input(
        "Search indexed documents...",
        placeholder="e.g., 'leave', 'benefits', 'training'",
        label_visibility="collapsed"
    )
    
    st.markdown("---")
    
    st.markdown("### Document Index")
    
    for doc in documents:
        with st.expander(f"📄 {doc['name']} ({doc['size']})"):
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Chunks", doc['chunks'])
            with col2:
                st.metric("Dimensions", doc['dimensions'])
            with col3:
                st.metric("Size", doc['size'])
            
            st.markdown("**Preview:**")
            st.text(doc['content'])
            
            st.markdown("**Actions:**")
            action_col1, action_col2 = st.columns(2)
            with action_col1:
                st.button(f"Search", key=f"search_{doc['name']}")
            with action_col2:
                st.button(f"Remove", key=f"delete_{doc['name']}")

# ============================================================================
# TAB 5: SYSTEM
# ============================================================================

with tab5:
    st.markdown("### System Architecture")
    
    st.markdown("#### Components")
    
    components = [
        ("Planning Engine", "Breaks down complex queries into steps", "success"),
        ("Reasoning Engine", "Analyzes context and selects tools", "success"),
        ("Calculator", "Mathematical computations", "success"),
        ("Web Search", "Internet information retrieval", "success"),
        ("Semantic Search", "Vector-based document search", "success"),
        ("Database Tool", "Structured data queries", "success"),
        ("API Integration", "External service calls", "success"),
        ("Summarizer", "Response synthesis", "success"),
        ("Report Generator", "CSV/PDF export", "success"),
        ("Vector Store", "FAISS embeddings", "success"),
        ("Transformers", "Semantic representations", "success"),
        ("Data Layer", "SQLite persistence", "success"),
    ]
    
    arch_cols = st.columns(2)
    for idx, (component, description, status) in enumerate(components):
        with arch_cols[idx % 2]:
            st.markdown(f"""
            <div class="premium-card">
                <strong style="color: #2d3e5f;">{component}</strong><br>
                <small style="color: #6b7280;">{description}</small><br><br>
                {render_status_badge(status)}
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("#### Statistics")
    
    sys_stat_cols = st.columns(3)
    
    with sys_stat_cols[0]:
        st.markdown(render_metric_card("384", "Embedding"), unsafe_allow_html=True)
        st.markdown(render_metric_card("2,847", "Indexed"), unsafe_allow_html=True)
    
    with sys_stat_cols[1]:
        st.markdown(render_metric_card("94.2%", "Relevance"), unsafe_allow_html=True)
        st.markdown(render_metric_card("127 ms", "Query Time"), unsafe_allow_html=True)
    
    with sys_stat_cols[2]:
        st.markdown(render_metric_card("99.9%", "Uptime"), unsafe_allow_html=True)
        st.markdown(render_metric_card("12,500", "Processed"), unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("#### Performance")
    
    perf_cols = st.columns(2)
    
    with perf_cols[0]:
        st.markdown("**Response Times**")
        perf_data = pd.DataFrame({
            "Operation": ["Planning", "Search", "Reasoning", "Report"],
            "Time (ms)": [45, 127, 89, 234]
        })
        st.dataframe(perf_data, use_container_width=True)
    
    with perf_cols[1]:
        st.markdown("**System Health**")
        health_data = pd.DataFrame({
            "Component": ["Vector DB", "SQL DB", "API", "Cache"],
            "Status": ["✓ OK", "✓ OK", "✓ OK", "✓ OK"]
        })
        st.dataframe(health_data, use_container_width=True)
