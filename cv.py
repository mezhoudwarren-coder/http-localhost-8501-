import streamlit as st

# --- CONFIGURATION DE LA PAGE ---
st.set_page_config(page_title="Warren Mezhoud | Data Marketing", page_icon="📈", layout="wide")

# --- STYLE PERSONNALISÉ (CSS) ---
st.markdown("""
    <style>
    .main { background-color: #f4f7f9; }
    .stProgress > div > div > div > div { background-color: #1E3A8A; }
    .experience-card {
        background-color: white;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #1E3A8A;
        margin-bottom: 20px;
        box-shadow: 2px 2px 10px rgba(0,0,0,0.05);
    }
    .skill-tag {
        background-color: #1E3A8A;
        color: white;
        padding: 2px 10px;
        border-radius: 15px;
        font-size: 0.8em;
    }
    </style>
    """, unsafe_allow_html=True)

# --- SIDEBAR (INFOS & CONTACT) ---
with st.sidebar:
    st.markdown("## 📍 Contact")
    st.write("📱 **+33 7 76 16 63 53**")
    st.write("📧 **mezhoudwarren@gmail.com**")
    st.write("🏠 Thiais / Villejuif, France")
    
    st.markdown("---")
    st.markdown("## 🌍 Langues")
    st.write("🇫🇷 **Français** : Maternel")
    st.write("🇬🇧 **Anglais** : Niveau B2")
    st.progress(75)
    
    st.markdown("---")
    st.markdown("## 💡 Soft Skills")
    skills = ["Travail en équipe", "Gestion du stress", "Communication", "Réactivité"]
    for s in skills:
        st.markdown(f"<span class='skill-tag'>{s}</span>", unsafe_allow_html=True)

# --- HEADER ---
col1, col2 = st.columns([2, 1])
with col1:
    st.title("Warren Mezhoud")
    st.subheader("🚀 Futur Alternant Data Marketing (Dès Juin 2025)")
    st.write("""
    Actuellement en **Bachelor Ingénierie Marketing et Data à l'Efrei Paris**, je combine une expertise technique 
    (SQL, Python, Data Analytics) avec une vision business acquise lors de mes expériences chez **LafargeHolcim**. 
    Je recherche un stage de 8 semaines suivi d'une alternance pour mettre la donnée au service de la performance marketing.
    """)

# --- SECTION : COMPÉTENCES TECHNIQUES ---
st.write("#")
st.header("🛠️ Stack Technique & Expertise")
c1, c2, c3, c4 = st.columns(4)

with c1:
    st.markdown("**Data Analysis**")
    st.progress(85)
    st.caption("Python, SQL (MySQL Workbench)")

with c2:
    st.markdown("**Marketing**")
    st.progress(80)
    st.caption("Segmentation, KPIs, Veille")

with c3:
    st.markdown("**Bureautique**")
    st.progress(95)
    st.caption("Suite Office, Google Analytics")

with c4:
    st.markdown("**Méthodologie**")
    st.progress(70)
    st.caption("Project Management, AI")

# --- SECTION : EXPÉRIENCES PROFESSIONNELLES ---
st.write("#")
st.header("💼 Parcours Professionnel")

# Expérience 1
with st.container():
    st.markdown(f"""
    <div class="experience-card">
        <h3>Stagiaire Assistant Data Marketing | LafargeHolcim</h3>
        <p style="color: gray;"><i>Juin 2024 - Juillet 2024 | Alfortville, France</i></p>
        <ul>
            <li>Analyse de données marketing pour l'optimisation des stratégies d'acquisition.</li>
            <li>Conception et suivi de tableaux de bord de performance.</li>
            <li>Segmentation d'audiences ciblées pour améliorer le ROI des campagnes.</li>
            <li>Réalisation d'une veille concurrentielle et technologique sur le marché.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

# Expérience 2 & 3
col_exp1, col_exp2 = st.columns(2)
with col_exp1:
    st.markdown(f"""
    <div class="experience-card">
        <h4>Hôte d'accueil | Costal</h4>
        <p style="color: gray;">Février 2024 - Présent | Paris</p>
        <p>Gestion des flux clients et optimisation de l'expérience utilisateur à l'accueil.</p>
    </div>
    """, unsafe_allow_html=True)

with col_exp2:
    st.markdown(f"""
    <div class="experience-card">
        <h4>Employé Polyvalent | Pizza Time</h4>
        <p style="color: gray;">Nov 2023 - Mai 2024 | Villejuif</p>
        <p>Conseil client, gestion des commandes et respect des process qualité.</p>
    </div>
    """, unsafe_allow_html=True)

# --- SECTION : FORMATION & ACADÉMIQUE ---
st.write("#")
st.header("🎓 Éducation & International")
col_edu1, col_edu2 = st.columns(2)

with col_edu1:
    st.write("**Bachelor Ingénierie Marketing & Data**")
    st.write("Efrei Paris | 2ème année (Prévu 2026)")
    st.write("*(Projet entrepreneurial de covoiturage, Gestion SQL d'un hôtel)*")

with col_edu2:
    st.write("**Mobilité Internationale - Estonie**")
    st.write("Taltech University")
    st.write("Focus : AI, Business Intelligence, Digital Ecosystem")

# --- SECTION : ASSOCIATIF & LOISIRS ---
st.write("#")
st.header("🌟 Engagement & Centres d'intérêt")
a1, a2, a3 = st.columns(3)

with a1:
    st.subheader("⚽ Management")
    st.write("**Efrei-Futsal (Manager)**")
    st.caption("Gestion d'une équipe de 4 personnes et organisation de compétitions.")

with a2:
    st.subheader("🎭 Théâtre")
    st.write("5 ans de pratique")
    st.caption("Aisance orale devant 300+ personnes.")

with a3:
    st.subheader("✈️ Voyages")
    st.write("Explorateur")
    st.caption("Indonésie, Sénégal, Cuba, Slovaquie.")

st.markdown("---")
st.markdown("<center>Warren Mezhoud © 2025</center>", unsafe_allow_html=True)
