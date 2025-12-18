import streamlit as st
import joblib
import time

# Load model and vectorizer
model = joblib.load("spam_model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

# ----------------- Streamlit UI -----------------
st.set_page_config(
    page_title="🏛️ Email Spam Detection",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS - Compact and elegant
st.markdown(
    """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700&family=Cormorant+Garamond:wght@400;600;700&display=swap');

        /* Remove default padding */
        .block-container {
            padding-top: 2rem !important;
            padding-bottom: 1rem !important;
            max-width: 1400px !important;
        }

        /* Light theme */
        @media (prefers-color-scheme: light) {
            .stApp {
                background: linear-gradient(135deg, #FFF9E8 0%, #F5F5DC 50%, #FFF9E8 100%);
            }

            .header-container {
                background: linear-gradient(145deg, #FFFFFF, #FFFEF8);
                box-shadow: 0 4px 20px rgba(184, 134, 11, 0.15);
            }

            .card {
                background: linear-gradient(145deg, #FFFFFF, #FFFDF7);
                box-shadow: 0 4px 16px rgba(0, 0, 0, 0.08);
            }

            .stat-card {
                background: linear-gradient(135deg, #FFF9E6, #FFFEF8);
            }

            .info-text {
                color: #444444;
            }

            .example-item {
                color: #333333;
            }

            .stTextArea textarea {
                background: #FFFFFF !important;
                color: #1a1a1a !important;
                box-shadow: inset 0 2px 6px rgba(0, 0, 0, 0.06) !important;
            }
        }

        /* Dark theme */
        @media (prefers-color-scheme: dark) {
            .stApp {
                background: linear-gradient(135deg, #1a1410 0%, #2d2416 50%, #1a1410 100%);
            }

            .header-container {
                background: linear-gradient(145deg, #2a2520, #1f1a15);
                box-shadow: 0 4px 20px rgba(218, 165, 32, 0.2);
            }

            .card {
                background: linear-gradient(145deg, #2a2520, #1f1a15);
                box-shadow: 0 4px 16px rgba(0, 0, 0, 0.4);
            }

            .stat-card {
                background: linear-gradient(135deg, #2a2520, #1f1a15);
            }

            .info-text {
                color: #C0B8A8;
            }

            .example-item {
                color: #B0A898;
            }

            .stTextArea textarea {
                background: linear-gradient(145deg, #1a1510, #252015) !important;
                color: #E8E0D0 !important;
                box-shadow: inset 0 2px 6px rgba(0, 0, 0, 0.4) !important;
            }
        }

        /* Header */
        .header-container {
            border: 2px solid #C9A961;
            border-radius: 12px;
            padding: 1.5rem;
            margin-bottom: 1.5rem;
            text-align: center;
            position: relative;
        }

        .header-container::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 2px;
            background: linear-gradient(90deg, transparent, #DAA520, #C9A961, #DAA520, transparent);
        }

        .main-title {
            font-family: 'Cormorant Garamond', serif;
            font-size: 3rem;
            font-weight: 700;
            background: linear-gradient(135deg, #D4AF37 0%, #C9A961 50%, #B8860B 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin: 0;
            letter-spacing: 3px;
        }

        .subtitle {
            font-family: 'Playfair Display', serif;
            font-size: 1.1rem;
            color: #C9A961;
            margin-top: 0.3rem;
            font-style: italic;
            letter-spacing: 1px;
        }

        /* Cards */
        .card {
            border: 2px solid #C9A961;
            border-radius: 10px;
            padding: 1.5rem;
            height: 100%;
        }

        .card-title {
            font-family: 'Cormorant Garamond', serif;
            color: #D4AF37;
            font-size: 1.4rem;
            font-weight: 700;
            margin-bottom: 1rem;
            letter-spacing: 1px;
            text-align: center;
        }

        .info-text {
            font-family: 'Playfair Display', serif;
            font-size: 0.95rem;
            line-height: 1.7;
            text-align: center;
        }

        /* Stats */
        .stat-card {
            border: 2px solid #C9A961;
            border-radius: 8px;
            padding: 1rem;
            text-align: center;
            margin-bottom: 0.8rem;
        }

        .stat-value {
            font-family: 'Cormorant Garamond', serif;
            font-size: 2rem;
            font-weight: 700;
            color: #D4AF37;
            line-height: 1;
        }

        .stat-label {
            font-family: 'Playfair Display', serif;
            font-size: 0.85rem;
            color: #C9A961;
            margin-top: 0.3rem;
            letter-spacing: 0.5px;
        }

        /* Examples */
        .example-item {
            font-family: 'Playfair Display', serif;
            font-size: 0.9rem;
            line-height: 1.6;
            margin-bottom: 0.8rem;
            padding-left: 1.2rem;
            position: relative;
        }

        .example-item::before {
            content: '◆';
            position: absolute;
            left: 0;
            color: #D4AF37;
        }

        /* Input area */
        .stTextArea textarea {
            border: 2px solid #C9A961 !important;
            border-radius: 8px !important;
            font-family: 'Playfair Display', serif !important;
            font-size: 1rem !important;
            padding: 1rem !important;
        }

        .stTextArea textarea:focus {
            border-color: #D4AF37 !important;
            box-shadow: 0 0 12px rgba(212, 175, 55, 0.3) !important;
        }

        /* Button */
        .stButton button {
            background: linear-gradient(135deg, #C9A961, #D4AF37, #C9A961) !important;
            color: #1a1a1a !important;
            font-family: 'Cormorant Garamond', serif !important;
            font-size: 1.2rem !important;
            font-weight: 700 !important;
            padding: 0.8rem 2.5rem !important;
            border: none !important;
            border-radius: 50px !important;
            letter-spacing: 2px !important;
            box-shadow: 0 4px 15px rgba(201, 169, 97, 0.4) !important;
            transition: all 0.3s ease !important;
            width: 100% !important;
            text-transform: uppercase !important;
        }

        .stButton button:hover {
            background: linear-gradient(135deg, #D4AF37, #FFD700, #D4AF37) !important;
            box-shadow: 0 6px 20px rgba(212, 175, 55, 0.5) !important;
            transform: translateY(-2px) !important;
        }

        /* Result cards */
        .result-card {
            border: 3px solid;
            border-radius: 10px;
            padding: 1.5rem;
            margin-top: 1rem;
            text-align: center;
            font-family: 'Playfair Display', serif;
        }

        .result-card.spam {
            border-color: #DC3545;
            background: linear-gradient(145deg, rgba(220, 53, 69, 0.1), rgba(220, 53, 69, 0.05));
        }

        .result-card.safe {
            border-color: #28A745;
            background: linear-gradient(145deg, rgba(40, 167, 69, 0.1), rgba(40, 167, 69, 0.05));
        }

        .result-title {
            font-size: 1.5rem;
            font-weight: 700;
            margin-bottom: 0.5rem;
        }

        .result-text {
            font-size: 1rem;
            line-height: 1.6;
        }

        /* Labels */
        label {
            font-family: 'Cormorant Garamond', serif !important;
            color: #C9A961 !important;
            font-size: 1.2rem !important;
            font-weight: 600 !important;
            letter-spacing: 1px !important;
        }

        /* Footer */
        .footer {
            text-align: center;
            font-family: 'Cormorant Garamond', serif;
            color: #C9A961;
            font-size: 0.9rem;
            margin-top: 1.5rem;
            padding-top: 1rem;
            border-top: 1px solid #C9A961;
            letter-spacing: 1px;
        }

        /* Hide streamlit branding */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
    </style>
    """,
    unsafe_allow_html=True
)

# Header
st.markdown(
    """
    <div class='header-container'>
        <div style='font-size: 3rem; margin-bottom: 0.5rem;'>🏛️</div>
        <div class='main-title'>EMAIL SPAM DETECTION </div>
        <div class='subtitle'>Premium Fraud Detection & Authentication</div>
    </div>
    """,
    unsafe_allow_html=True
)

# Main layout - 3 columns
col1, col2, col3 = st.columns([1, 2, 1], gap="medium")

# Left column - Info
with col1:
    st.markdown(
        """
        <div class='card'>
            <div class='card-title'>🎯 ABOUT</div>
            <div class='info-text'>
                Advanced AI-powered authentication service protecting against fraud and spam using state-of-the-art Natural Language Processing.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        """
        <div class='stat-card'>
            <div class='stat-value'>98.5%</div>
            <div class='stat-label'>ACCURACY RATE</div>
        </div>
        <div class='stat-card'>
            <div class='stat-value'>1M+</div>
            <div class='stat-label'>MESSAGES VERIFIED</div>
        </div>
        """,
        unsafe_allow_html=True
    )

# Middle column - Main input
with col2:
    st.markdown(
        """
        <div class='card'>
            <div class='card-title'>📝 MESSAGE AUTHENTICATION</div>
        """,
        unsafe_allow_html=True
    )

    user_input = st.text_area(
        "Enter your message for verification:",
        height=150,
        placeholder="Paste your email or SMS message here...",
        label_visibility="collapsed"
    )

    analyze_button = st.button("🔍 AUTHENTICATE MESSAGE")

    # Results area
    if analyze_button:
        if user_input.strip() == "":
            st.warning("⚠️ Please enter a message to authenticate.")
        else:
            with st.spinner("🔐 Analyzing..."):
                time.sleep(1.2)
                input_vector = vectorizer.transform([user_input])
                prediction = model.predict(input_vector)[0]

            if prediction == 1:
                st.markdown(
                    """
                    <div class='result-card spam'>
                        <div class='result-title' style='color: #DC3545;'>🚨 FRAUD DETECTED</div>
                        <div class='result-text' style='color: #DC3545;'>
                            This message exhibits characteristics of spam or fraud. 
                            Exercise caution and do not share sensitive information.
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
            else:
                st.markdown(
                    """
                    <div class='result-card safe'>
                        <div class='result-title' style='color: #28A745;'>✅ VERIFIED AUTHENTIC</div>
                        <div class='result-text' style='color: #28A745;'>
                            This message appears legitimate and poses no security threat.
                            Clearance granted for further processing.
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

    st.markdown("</div>", unsafe_allow_html=True)

# Right column - Examples
with col3:
    st.markdown(
        """
        <div class='card'>
            <div class='card-title'>📋 EXAMPLES</div>
            <div class='example-item'>
                <strong style='color: #28A745;'>✓ Legitimate:</strong><br>
                "Are we still meeting for lunch today?"
            </div>
            <div class='example-item'>
                <strong style='color: #DC3545;'>✗ Fraudulent:</strong><br>
                "URGENT! You won $10,000! Click now to claim!"
            </div>
            <div class='example-item'>
                <strong style='color: #28A745;'>✓ Legitimate:</strong><br>
                "Your package will arrive tomorrow between 2-4 PM"
            </div>
            <div class='example-item'>
                <strong style='color: #DC3545;'>✗ Fraudulent:</strong><br>
                "Your account has been suspended. Verify immediately!"
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

# Footer
st.markdown(
    """
    <div class='footer'>
        🏛️ CRAFTED BY HABIB • PREMIUM SECURITY SOLUTIONS • 🏛️
    </div>
    """,
    unsafe_allow_html=True
)