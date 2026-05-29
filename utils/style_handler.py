import streamlit as st

def inject_custom_css():
    """
    Injects custom CSS styles to override default Streamlit styles,
    creating a premium glassmorphic dark interface with Outfit typography.
    """
    css = """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&display=swap');

    /* Override Streamlit's default red/orange primary color with premium Indigo */
    :root {
      --primary-color: #4f46e5 !important;
    }

    /* Global typography & Background overrides (no font-family !important globally) */
    html, body, [data-testid="stAppViewContainer"] {
      font-family: 'Outfit', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    }

    [data-testid="stAppViewContainer"] {
      background: var(--background-color) !important;
    }

    /* Sidebar styling */
    [data-testid="stSidebar"] {
      background-color: var(--secondary-background-color) !important;
      border-right: 1px solid rgba(128, 128, 128, 0.1) !important;
    }

    /* Target standard text tags to prevent overriding Streamlit's icon fonts (which use custom spans/divs) */
    h1, h2, h3, h4, h5, h6, p, label, li, a, button, input, textarea, select, option, .stMarkdown, .stText, [data-testid="stWidgetLabel"] {
      font-family: 'Outfit', sans-serif !important;
    }

    /* Header bar transparency */
    [data-testid="stHeader"] {
      background-color: transparent !important;
      background: transparent !important;
      border-bottom: none !important;
    }

    /* Elegant Title adapting to the theme */
    .gradient-title {
      color: var(--text-color) !important;
      font-weight: 800 !important;
      font-size: 2.8rem !important;
      margin-bottom: 0.2rem !important;
      text-align: center;
      letter-spacing: -1px;
    }
    .sub-caption {
      text-align: center;
      color: var(--text-color) !important;
      opacity: 0.7;
      font-size: 1.05rem !important;
      margin-bottom: 1.8rem !important;
    }

    /* Clean Card-style Expander (Adapts to background) */
    div[data-testid="stExpander"] {
      background: var(--background-color) !important;
      border: 1px solid rgba(128, 128, 128, 0.18) !important;
      border-radius: 12px !important;
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.02) !important;
      margin-bottom: 1rem !important;
      padding: 0.2rem !important;
    }
    
    /* Force expander header components to be transparent with readable text */
    div[data-testid="stExpander"] summary {
      background-color: transparent !important;
      color: var(--text-color) !important;
      font-weight: 600 !important;
    }
    div[data-testid="stExpander"] summary:hover {
      background-color: rgba(128, 128, 128, 0.05) !important;
    }
    div[data-testid="stExpander"] [role="button"] {
      background-color: transparent !important;
    }
    div[data-testid="stExpander"] details {
      background-color: transparent !important;
    }
    div[data-testid="stExpander"] div[data-testid="stExpanderDetails"] {
      background-color: transparent !important;
      color: var(--text-color) !important;
    }

    /* Primary Button Styling (Submit) */
    div.stButton button[data-testid*="primary"],
    button[data-testid*="primary"] {
      background: var(--primary-color) !important;
      background-color: var(--primary-color) !important;
      color: #ffffff !important;
      border: none !important;
      border-radius: 8px !important;
      padding: 0.6rem 1.4rem !important;
      font-weight: 600 !important;
      transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1) !important;
      box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.08) !important;
      width: 100% !important;
      white-space: nowrap !important;
      display: inline-flex !important;
      align-items: center !important;
      justify-content: center !important;
      gap: 0.5rem !important;
    }
    div.stButton button[data-testid*="primary"]:hover,
    button[data-testid*="primary"]:hover {
      transform: translateY(-1px) !important;
      box-shadow: 0 6px 12px rgba(0, 0, 0, 0.12) !important;
      filter: brightness(0.9);
    }
    div.stButton button[data-testid*="primary"]:active,
    button[data-testid*="primary"]:active {
      transform: translateY(0px) !important;
    }
    div.stButton button[data-testid*="primary"]:disabled,
    button[data-testid*="primary"]:disabled {
      background-color: rgba(128, 128, 128, 0.15) !important;
      background: rgba(128, 128, 128, 0.15) !important;
      color: rgba(128, 128, 128, 0.6) !important;
      border: 1px solid rgba(128, 128, 128, 0.1) !important;
      box-shadow: none !important;
      transform: none !important;
      cursor: not-allowed !important;
    }

    /* Secondary Button Styling (Utilities) */
    div.stButton button[data-testid*="secondary"],
    button[data-testid*="secondary"] {
      background: var(--background-color) !important;
      color: var(--text-color) !important;
      border: 1px solid rgba(128, 128, 128, 0.2) !important;
      border-radius: 8px !important;
      padding: 0.4rem 0.5rem !important;
      font-size: 0.85rem !important;
      font-weight: 500 !important;
      transition: all 0.2s ease !important;
      width: 100% !important;
      white-space: nowrap !important;
      display: inline-flex !important;
      align-items: center !important;
      justify-content: center !important;
      gap: 0.3rem !important;
    }
    div.stButton button[data-testid*="secondary"]:hover,
    button[data-testid*="secondary"]:hover {
      background: rgba(128, 128, 128, 0.08) !important;
      border-color: rgba(128, 128, 128, 0.3) !important;
    }
    div.stButton button[data-testid*="secondary"]:active,
    button[data-testid*="secondary"]:active {
      transform: translateY(0px) !important;
    }

    /* Selectboxes / Dropdowns */
    div[data-baseweb="select"] {
      background-color: var(--background-color) !important;
      border: 1px solid rgba(128, 128, 128, 0.2) !important;
      border-radius: 8px !important;
    }
    div[data-baseweb="select"] > div {
      background-color: transparent !important;
      color: var(--text-color) !important;
    }
    div[data-baseweb="popover"] {
      background-color: var(--background-color) !important;
      border: 1px solid rgba(128, 128, 128, 0.2) !important;
      border-radius: 8px !important;
      box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.05) !important;
    }
    div[data-baseweb="popover"] li {
      background-color: transparent !important;
      color: var(--text-color) !important;
    }
    div[data-baseweb="popover"] li:hover {
      background-color: rgba(128, 128, 128, 0.08) !important;
    }

    /* Text Inputs styling */
    div[data-testid="stTextInput"] div[data-baseweb="input"] {
      background-color: var(--secondary-background-color) !important;
      border: 1px solid rgba(128, 128, 128, 0.25) !important;
      border-radius: 8px !important;
    }
    div[data-testid="stTextInput"] input {
      color: var(--text-color) !important;
      background-color: transparent !important;
    }
    div[data-testid="stTextInput"] div[data-baseweb="input"]:focus-within {
      border-color: var(--primary-color) !important;
      box-shadow: 0 0 0 2px color-mix(in srgb, var(--primary-color) 10%, transparent) !important;
    }

    /* Sidebar text input override to provide visual contrast */
    [data-testid="stSidebar"] div[data-testid="stTextInput"] div[data-baseweb="input"] {
      background-color: var(--background-color) !important;
      border: 1px solid rgba(128, 128, 128, 0.4) !important;
    }

    /* File Uploader styling */
    div[data-testid="stFileUploader"] {
      background: var(--background-color) !important;
      border: 1px dashed rgba(128, 128, 128, 0.3) !important;
      border-radius: 10px !important;
      padding: 10px !important;
    }
    div[data-testid="stFileUploader"] section {
      background-color: transparent !important;
    }
    div[data-testid="stFileUploader"] div[role="button"] {
      background-color: var(--secondary-background-color) !important;
      border: 1px solid rgba(128, 128, 128, 0.2) !important;
      color: var(--text-color) !important;
    }
    div[data-testid="stFileUploader"] div[role="button"]:hover {
      background-color: rgba(128, 128, 128, 0.08) !important;
      border-color: var(--primary-color) !important;
    }

    /* Chat Messages styling with adaptive color-mix tinting */
    div[data-testid="stChatMessage"] {
      border-radius: 12px !important;
      padding: 1rem !important;
      margin-bottom: 0.8rem !important;
      box-shadow: 0 2px 8px rgba(0, 0, 0, 0.02) !important;
      transition: all 0.2s ease !important;
    }
    div[data-testid="stChatMessage"]:hover {
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.04) !important;
    }

    /* User Message specific background & border */
    div[data-testid="stChatMessage"][data-test-avatar="user"] {
      background: color-mix(in srgb, var(--primary-color) 8%, transparent) !important;
      border: 1px solid color-mix(in srgb, var(--primary-color) 15%, transparent) !important;
      border-left: 4px solid var(--primary-color) !important;
    }

    /* Assistant Message specific background & border */
    div[data-testid="stChatMessage"][data-test-avatar="assistant"] {
      background: var(--secondary-background-color) !important;
      border: 1px solid rgba(128, 128, 128, 0.15) !important;
      border-left: 4px solid var(--text-color) !important;
    }

    /* Bottom Chat Input box */
    div[data-testid="stChatInput"] {
      background-color: var(--background-color) !important;
      border: 1px solid rgba(128, 128, 128, 0.2) !important;
      border-radius: 12px !important;
      box-shadow: 0 4px 20px rgba(0, 0, 0, 0.03) !important;
    }
    div[data-testid="stChatInput"] textarea {
      background-color: transparent !important;
      color: var(--text-color) !important;
    }

    /* System notifications & alerts */
    div[data-testid="stNotification"] {
      border-radius: 10px !important;
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.03) !important;
    }

    /* Input borders focus */
    input:focus, textarea:focus, select:focus {
      border-color: var(--primary-color) !important;
      box-shadow: 0 0 0 2px color-mix(in srgb, var(--primary-color) 10%, transparent) !important;
    }

    /* Custom Scrollbars matching the active theme */
    ::-webkit-scrollbar {
      width: 7px;
    }
    ::-webkit-scrollbar-track {
      background: var(--background-color);
    }
    ::-webkit-scrollbar-thumb {
      background: rgba(128, 128, 128, 0.3);
      border-radius: 4px;
    }
    ::-webkit-scrollbar-thumb:hover {
      background: rgba(128, 128, 128, 0.5);
    }
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)
