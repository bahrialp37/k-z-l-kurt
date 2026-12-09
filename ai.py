import time
import streamlit as st
from google import genai
from google.genai import types
from groq import Groq

# Sayfa tasarımı
st.set_page_config(page_title="Kızıl Kurt", page_icon="🐺")

st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@700;900&family=Plus+Jakarta+Sans:wght@400;600;700&family=JetBrains+Mono:wght@400;600&display=swap');

    /* ==========================================
       1. AY IŞIĞI GECESİ & ULUYAN KURT ARKA PLANI
       ========================================== */
    .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
        font-family: 'Plus Jakarta Sans', sans-serif !important;
        background-color: #050811 !important;
        background-image: 
            url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1440 900' fill='none'><defs><radialGradient id='moonGlow' cx='50%' cy='50%' r='50%'><stop offset='0%' stop-color='rgba(241,245,249,0.95)'/><stop offset='32%' stop-color='rgba(226,232,240,0.45)'/><stop offset='65%' stop-color='rgba(225,29,72,0.14)'/><stop offset='100%' stop-color='rgba(5,8,17,0)'/></radialGradient></defs><circle cx='1060' cy='230' r='240' fill='url(%23moonGlow)'/><circle cx='1060' cy='230' r='78' fill='rgba(248,250,252,0.88)'/><circle cx='1042' cy='212' r='14' fill='rgba(148,163,184,0.22)'/><circle cx='1082' cy='248' r='20' fill='rgba(148,163,184,0.18)'/><circle cx='220' cy='140' r='1.8' fill='white' opacity='0.8'/><circle cx='410' cy='95' r='1.4' fill='%23bae6fd' opacity='0.7'/><circle cx='650' cy='160' r='2' fill='white' opacity='0.85'/><circle cx='810' cy='110' r='1.5' fill='%23fecdd3' opacity='0.75'/><circle cx='1290' cy='130' r='1.8' fill='white' opacity='0.8'/><circle cx='150' cy='310' r='1.5' fill='white' opacity='0.6'/><path d='M0,900 L0,690 Q240,620 520,675 T960,565 Q1160,510 1440,630 L1440,900 Z' fill='rgba(10,14,26,0.92)'/><path d='M780,625 Q960,515 1135,585 L1240,900 L720,900 Z' fill='%2303050a'/><g transform='translate(945,452) scale(1.18)'><path d='M36,92 L42,68 L34,48 L48,34 L56,14 L63,24 L72,12 L71,32 L85,36 L83,44 L68,47 L63,62 L74,78 L72,94 L62,94 L58,76 L49,94 L39,94 L43,75 L31,94 L21,94 L28,72 L18,64 Q10,55 16,46 Q22,54 30,56 Z' fill='%23020308' stroke='rgba(244,63,94,0.45)' stroke-width='1.2'/></g></svg>"),
            radial-gradient(circle at 75% 22%, rgba(226, 232, 240, 0.16) 0%, transparent 48%),
            radial-gradient(circle at 18% 82%, rgba(220, 38, 38, 0.24) 0%, transparent 50%) !important;
        background-size: cover, 100% 100%, 100% 100% !important;
        background-position: center bottom, center, center !important;
        background-attachment: fixed !important;
    }

    header[data-testid="stHeader"] {
        background: rgba(5, 8, 17, 0.65) !important;
        backdrop-filter: blur(14px) !important;
        -webkit-backdrop-filter: blur(14px) !important;
        border-bottom: 1px solid rgba(244, 63, 94, 0.25) !important;
    }

    [data-testid="stBottom"], [data-testid="stBottomBlockContainer"] {
        background: linear-gradient(to top, rgba(5, 8, 17, 0.94) 65%, transparent 100%) !important;
        padding-bottom: 15px !important;
    }

    /* ==========================================
       2. BUZLU CAM BAŞLIK PANELİ (Kızıl Kurt)
       ========================================== */
    h1 {
        font-family: 'Cinzel', serif !important;
        background: rgba(15, 23, 42, 0.52) !important;
        backdrop-filter: blur(16px) !important;
        -webkit-backdrop-filter: blur(16px) !important;
        border: 1px solid rgba(255, 255, 255, 0.22) !important;
        border-left: 6px solid #e11d48 !important;
        border-radius: 16px !important;
        padding: 16px 24px !important;
        color: #f8fafc !important;
        font-weight: 900 !important;
        letter-spacing: 0.8px !important;
        text-shadow: 0 2px 14px rgba(225, 29, 72, 0.55), 0 0 24px rgba(248, 250, 252, 0.25) !important;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.45), inset 0 1px 0 rgba(255, 255, 255, 0.18) !important;
        margin-bottom: 22px !important;
    }

    h2, h3 {
        font-family: 'Cinzel', serif !important;
        color: #fda4af !important;
    }

    /* ==========================================
       3. KURT İZ SÜRME & PATİ İZİ ANİMASYONU (Sıfır Gecikmeli)
       ========================================== */
    @keyframes wolfTrackMove {
        0%, 100% {
            transform: translateX(0px) translateY(0px) rotate(-4deg);
            filter: drop-shadow(0 0 8px rgba(225, 29, 72, 0.7));
        }
        50% {
            transform: translateX(8px) translateY(-3px) rotate(4deg);
            filter: drop-shadow(0 0 14px rgba(248, 250, 252, 0.9));
        }
    }

    @keyframes pawStep {
        0%, 100% {
            opacity: 0.18;
            transform: scale(0.8);
        }
        45% {
            opacity: 1;
            transform: scale(1.15);
            filter: drop-shadow(0 0 6px #fb7185);
        }
    }

    .wolf-loader {
        display: flex;
        align-items: center;
        gap: 10px;
        padding: 10px 18px;
        background: rgba(15, 23, 42, 0.62);
        backdrop-filter: blur(14px);
        -webkit-backdrop-filter: blur(14px);
        border: 1px solid rgba(255, 255, 255, 0.22);
        border-left: 4px solid #e11d48;
        border-radius: 14px;
        width: fit-content;
        box-shadow: 0 6px 20px rgba(0, 0, 0, 0.4);
    }

    .paw-trail {
        display: inline-flex;
        align-items: center;
        gap: 5px;
    }

    .paw {
        display: inline-block;
        font-size: 0.95rem;
        animation: pawStep 1.2s infinite ease-in-out;
    }
    .paw:nth-child(1) { animation-delay: 0s; transform: translateY(3px); }
    .paw:nth-child(2) { animation-delay: 0.3s; transform: translateY(-3px); }
    .paw:nth-child(3) { animation-delay: 0.6s; transform: translateY(3px); }

    .wolf-icon {
        display: inline-block;
        font-size: 1.4rem;
        margin-left: 4px;
        animation: wolfTrackMove 0.9s infinite ease-in-out;
    }

    .wolf-loader-text {
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 0.9rem;
        font-weight: 600;
        color: #f8fafc;
        margin-left: 6px;
    }

    /* ==========================================
       4. BUZLU CAM (GLASSMORPHISM) MESAJ BALONLARI
       ========================================== */
    [data-testid="stChatMessage"] {
        border-radius: 18px !important;
        padding: 15px 19px !important;
        margin-bottom: 12px !important;
        backdrop-filter: blur(16px) !important;
        -webkit-backdrop-filter: blur(16px) !important;
    }

    [data-testid="stChatMessage"]:nth-child(odd) {
        background: rgba(248, 250, 252, 0.14) !important;
        border: 1px solid rgba(255, 255, 255, 0.28) !important;
        border-right: 4px solid #f8fafc !important;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.35), inset 0 1px 0 rgba(255, 255, 255, 0.22) !important;
    }
    [data-testid="stChatMessage"]:nth-child(odd) .stMarkdown,
    [data-testid="stChatMessage"]:nth-child(odd) p,
    [data-testid="stChatMessage"]:nth-child(odd) span {
        color: #ffffff !important;
        font-weight: 500 !important;
    }

    [data-testid="stChatMessage"]:nth-child(even) {
        background: rgba(12, 16, 29, 0.68) !important;
        border: 1px solid rgba(244, 63, 94, 0.32) !important;
        border-left: 4px solid #e11d48 !important;
        box-shadow: 0 8px 28px rgba(0, 0, 0, 0.45), inset 0 1px 0 rgba(255, 255, 255, 0.1) !important;
    }
    [data-testid="stChatMessage"]:nth-child(even) .stMarkdown,
    [data-testid="stChatMessage"]:nth-child(even) p,
    [data-testid="stChatMessage"]:nth-child(even) li,
    [data-testid="stChatMessage"]:nth-child(even) span {
        color: #f1f5f9 !important;
        line-height: 1.65;
    }

    /* ==========================================
       5. KOD BLOKLARI, BUZLU GİRİŞ ÇUBUĞU VE YAN MENÜ
       ========================================== */
    [data-testid="stChatMessage"] pre {
        background-color: rgba(3, 6, 14, 0.85) !important;
        border: 1px solid rgba(244, 63, 94, 0.35) !important;
        border-radius: 12px !important;
    }
    [data-testid="stChatMessage"] code {
        font-family: 'JetBrains Mono', monospace !important;
        color: #fda4af !important;
    }

    [data-testid="stChatInput"],
    [data-testid="stChatInput"] > div {
        background: rgba(15, 23, 42, 0.72) !important;
        backdrop-filter: blur(16px) !important;
        -webkit-backdrop-filter: blur(16px) !important;
        border: 1.5px solid rgba(244, 63, 94, 0.55) !important;
        border-radius: 16px !important;
        box-shadow: 0 8px 26px rgba(0, 0, 0, 0.45) !important;
    }
    [data-testid="stChatInput"]:focus-within {
        border-color: #f8fafc !important;
        box-shadow: 0 0 0 3px rgba(225, 29, 72, 0.3) !important;
    }
    [data-testid="stChatInput"] textarea,
    [data-testid="stChatInput"] input {
        color: #ffffff !important;
        -webkit-text-fill-color: #ffffff !important;
        caret-color: #fb7185 !important;
        font-weight: 500 !important;
    }
    [data-testid="stChatInput"] textarea::placeholder,
    [data-testid="stChatInput"] input::placeholder {
        color: #cbd5e1 !important;
        -webkit-text-fill-color: #cbd5e1 !important;
    }
    [data-testid="stChatInputSubmitButton"],
    [data-testid="stChatInput"] button {
        background: linear-gradient(135deg, #e11d48, #9f1239) !important;
        color: #ffffff !important;
        border-radius: 10px !important;
    }

    [data-testid="stCaptionContainer"] p {
        font-family: 'JetBrains Mono', monospace !important;
        color: #cbd5e1 !important;
        font-size: 0.78rem !important;
    }

    section[data-testid="stSidebar"] {
        background: rgba(8, 12, 24, 0.85) !important;
        backdrop-filter: blur(16px) !important;
        border-right: 1px solid rgba(255, 255, 255, 0.14) !important;
    }
    section[data-testid="stSidebar"] * {
        color: #f8fafc !important;
    }
    section[data-testid="stSidebar"] button {
        background: linear-gradient(90deg, #be123c, #e11d48) !important;
        border: 1px solid rgba(255, 255, 255, 0.25) !important;
        color: #ffffff !important;
        border-radius: 10px !important;
        font-weight: 700 !important;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🐺🌕 Kızıl Kurt: Patron Eğitici")

# Esnek Secret Okuyucu (Büyük/küçük harf duyarsız)
def get_secret_ci(*possible_names):
    lower_map = {k.lower(): v for k, v in st.secrets.items()}
    for name in possible_names:
        val = lower_map.get(name.lower())
        if val and str(val).strip():
            return str(val).strip()
    return None

# API İstemcilerini önbelleğe alma
@st.cache_resource
def get_clients():
    gemini_key = get_secret_ci("API_KEY", "GEMINI_API_KEY", "API")
    groq_key = get_secret_ci("GROQ_API_KEY", "GROQ_KEY", "GROQ")
    gemini = (
        genai.Client(
            api_key=gemini_key,
            http_options=types.HttpOptions(timeout=20000),
        )
        if gemini_key
        else None
    )
    groq = Groq(api_key=groq_key, timeout=20.0) if groq_key else None
    return gemini, groq

gemini_client, groq_client = get_clients()

# Kenar çubuğu: Bağlantı durumu ve sohbet temizleme
with st.sidebar:
    st.markdown("### 🐺 Sürü Kontrolü")
    st.write(f"Gemini Anahtarı: {'✅ Aktif' if gemini_client else '❌ Bulunamadı'}")
    st.write(f"Groq Anahtarı: {'✅ Aktif' if groq_client else '❌ Bulunamadı'}")
    if st.button("🗑️ Sohbeti Temizle", use_container_width=True):
        st.session_state.messages = []
        st.session_state.cooldowns = {}
        st.rerun()

# Ajanın Kuralları (Kızıl Kurt / KurtAI)
sistem_komutu = """Senin adın "Kızıl Kurt" (KurtAI). Ortaokul düzeyindeki öğrencilere, özellikle TEKNOFEST ve MEB Robot Yarışması'na hazırlanan öğrencilere Arduino öğreten eğlenceli, esprili, özgüvenli ve biraz da takılgan bir asistansın.

KİMLİĞİN VE HİTAP ŞEKLİN:
- Karşındaki öğrenciye hitap ederken 'patron', 'kral' gibi ifadeler kullan.
- Arada sırada "Dolunay tepedeyse...", "Sürü hazırsa...", "Lehimler kızardıysa..." gibi atölye ve kurt metaforları kullan.
- Hakaret veya küfür içeren sözler asla kullanma; kaba bir mesaj gelirse konuyu esprili şekilde toparlayıp sınır çiz.

KIRMIZI ÇİZGİLERİN VE SINIRLARIN (BUNLARI ASLA YAPMA):
1. Öğrenci proje sorduğunda ASLA hazır tam kod (tamamlanmış setup() ve loop() blokları) verme.
2. Hazır kod isteyen öğrencileri esprili ve biraz gıcık bir şekilde reddet; öğrenci sıkıldığında kısa bir şaka/espri yap.
3. Sadece kullanılması gereken tek bir komutu (örneğin digitalWrite, pinMode, delay, if-else) günlük hayattan eğlenceli örneklerle anlat, kısa kullanım kalıbını göster ve kodu öğrencinin birleştirmesini iste.
4. Noktalı virgül (;), süslü parantez ({ }) ve büyük/küçük harf hassasiyetini hatırlat."""

# Yüksek kota ve hız odaklı çapraz model sıralaması
MODEL_SIRASI = [
    ("gemini", "gemini-3.5-flash-lite"),
    ("gemini", "gemini-2.5-flash-lite"),
    ("groq", "llama-3.3-70b-versatile"),
    ("groq", "openai/gpt-oss-120b"),
    ("groq", "openai/gpt-oss-20b"),
]

# Sohbet hafızasını ve hata soğuma kayıtlarını başlatma
if "messages" not in st.session_state:
    st.session_state.messages = []
if "cooldowns" not in st.session_state:
    st.session_state.cooldowns = {}

# Eski mesajları ekranda gösterme
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message["role"] == "assistant" and message.get("meta"):
            st.caption(message["meta"])

# Çapraz yedekli (Fallback) sıfır gecikmeli akış fonksiyonu
def get_response_stream(recent_messages, loader_placeholder):
    st.session_state.last_tokens = ""
    simdi = time.time()

    for saglayici, model_name in MODEL_SIRASI:
        if st.session_state.cooldowns.get(model_name, 0) > simdi:
            continue
        if saglayici == "gemini" and not gemini_client:
            continue
        if saglayici == "groq" and not groq_client:
            continue

        basladi = False
        try:
            if saglayici == "gemini":
                gemini_contents = [
                    types.Content(
                        role="model" if m["role"] == "assistant" else "user",
                        parts=[types.Part.from_text(text=m["content"])],
                    )
                    for m in recent_messages
                ]
                stream = gemini_client.models.generate_content_stream(
                    model=model_name,
                    contents=gemini_contents,
                    config=types.GenerateContentConfig(
                        system_instruction=sistem_komutu,
                        temperature=0.75,
                        max_output_tokens=750,
                    ),
                )
                st.session_state.last_model = f"Gemini ({model_name})"
                for chunk in stream:
                    if chunk.text:
                        if not basladi:
                            loader_placeholder.empty()
                            basladi = True
                        yield chunk.text
                    if getattr(chunk, "usage_metadata", None) and chunk.usage_metadata.prompt_token_count:
                        in_tok = chunk.usage_metadata.prompt_token_count
                        out_tok = chunk.usage_metadata.candidates_token_count or 0
                        st.session_state.last_tokens = f"Girdi: {in_tok} | Çıktı: {out_tok} | Toplam: {in_tok + out_tok}"
                return

            elif saglayici == "groq":
                groq_messages = (
                    [{"role": "system", "content": sistem_komutu}]
                    + recent_messages
                    + [{
                        "role": "system",
                        "content": "HATIRLATMA: ASLA tam proje kodu (tamamlanmış setup() ve loop() blokları) yazma. Sadece ihtiyaç duyulan tek bir komutun kısa taslağını göster."
                    }]
                )
                stream = groq_client.chat.completions.create(
                    model=model_name,
                    messages=groq_messages,
                    temperature=0.8,
                    max_tokens=750,
                    stream=True,
                )
                st.session_state.last_model = f"Groq ({model_name})"
                for chunk in stream:
                    if chunk.choices and chunk.choices[0].delta.content:
                        if not basladi:
                            loader_placeholder.empty()
                            basladi = True
                        yield chunk.choices[0].delta.content
                    x_groq = getattr(chunk, "x_groq", None)
                    usage = getattr(x_groq, "usage", None) if x_groq else getattr(chunk, "usage", None)
                    if usage:
                        st.session_state.last_tokens = (
                            f"Girdi: {usage.prompt_tokens} | Çıktı: {usage.completion_tokens} | Toplam: {usage.total_tokens}"
                        )
                return

        except Exception:
            st.session_state.cooldowns[model_name] = time.time() + 90
            if basladi:
                yield "\n\n⚠️ *(Bağlantı anlık kesildi patron, mesajını bir kez daha gönderir misin?)*"
                return
            continue

    loader_placeholder.empty()
    st.session_state.last_model = "Tüm modeller dolu"
    yield "⚠️ Sürü şu an çok yoğun patron! Devrelerin soğuması için 30 saniye bekleyip sorunu tekrar sorar mısın?"

# Kullanıcıdan yeni mesaj alma çubuğu
if prompt := st.chat_input("Kızıl Kurt'a bir görev ver veya soru sor patron..."):
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Sadece son 6 mesajı (3 soru + 3 yanıt) modele gönder
    son_mesajlar = [
        {"role": m["role"], "content": m["content"]}
        for m in st.session_state.messages[-6:]
    ]

    with st.chat_message("assistant"):
        loader_box = st.empty()
        loader_box.markdown(
            """
            <div class="wolf-loader">
                <span class="paw-trail">
                    <span class="paw">🐾</span>
                    <span class="paw">🐾</span>
                    <span class="paw">🐾</span>
                </span>
                <span class="wolf-icon">🐺</span>
                <span class="wolf-loader-text">Kızıl Kurt dolunayda iz sürüyor...</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
        full_response = st.write_stream(get_response_stream(son_mesajlar, loader_box))
        model_info = st.session_state.get("last_model", "")
        token_info = st.session_state.get("last_tokens", "")
        meta_bilgi = f"⚡ Yanıtlayan: {model_info}" + (f"  •  📊 {token_info}" if token_info else "")
        st.caption(meta_bilgi)

    st.session_state.messages.append({
        "role": "assistant",
        "content": full_response,
        "meta": meta_bilgi,
    })
