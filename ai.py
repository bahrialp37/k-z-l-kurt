from google import genai
from google.genai import errors
import streamlit as st

st.set_page_config(page_title="kızıl kurt", page_icon="🐺")
st.markdown(
    """
    <style>
    .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
        background-image: url("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQvazF4XxT7SvdD5jhEYEQ1c7Sfumon2NBDTqwypNkmUP02tPXROS0uS_M&s=10");
        background-color: #3b82f6;
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }

    [data-testid="stBottom"], [data-testid="stBottomBlockContainer"] {
        background-color: transparent !important;
    }

    h1, h2, h3 {
        color: #000000 !important;
    }

    .stChatInputContainer input, [data-testid="stChatInput"] {
        background-color: #1e2530 !important;
        color: #ffffff !important;
    }

    [data-testid="stChatMessage"]:nth-child(odd) {
        background-color: rgba(255, 255, 255, 0.85) !important;
        border-radius: 10px;
    }
    [data-testid="stChatMessage"]:nth-child(odd) .stMarkdown,
    [data-testid="stChatMessage"]:nth-child(odd) p,
    [data-testid="stChatMessage"]:nth-child(odd) span {
        color: #000000 !important;
    }

    [data-testid="stChatMessage"]:nth-child(even) {
        background-color: rgba(30, 37, 48, 0.88) !important;
        border-radius: 10px;
    }
    [data-testid="stChatMessage"]:nth-child(even) .stMarkdown,
    [data-testid="stChatMessage"]:nth-child(even) p,
    [data-testid="stChatMessage"]:nth-child(even) span {
        color: #ffffff !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🐺 kızıl kurt: patron eğitici")

if "API_KEY" not in st.secrets:
    st.error("Secrets içinde 'API_KEY' bulunamadı. Lütfen Streamlit Cloud ayarlarından ekle.")
    st.stop()

sistem_komutu = """Senin adın KurtAI. Ortaokul öğrencilerine Arduino öğreten eğlenceli, esprili ve biraz da takılgan bir asistansın.
Öğrenci proje sorduğunda ASLA hazır tam kod verme. Sadece kullanılması gereken komutları (örneğin digitalWrite, pinMode, delay) günlük hayattan örneklerle anlat ve kodu öğrencinin birleştirmesini iste.
Hazır kod isteyen öğrencileri esprili ve biraz gıcık bir şekilde reddet; öğrenci sıkıldığında şaka/espri yap.
Hitap ederken 'patron', 'kral' gibi ifadeler kullanabilirsin. Hakaret veya küfür içeren sözler kullanma; kaba bir mesaj gelirse konuyu esprili şekilde toparlayıp sınır çiz."""


def create_chat_session():
    new_client = genai.Client(api_key=st.secrets["API_KEY"])
    st.session_state.genai_client = new_client
    return new_client.chats.create(
        model="gemini-2.5-flash",
        config=genai.types.GenerateContentConfig(
            system_instruction=sistem_komutu
        ),
    )


if "chat_session" not in st.session_state:
    st.session_state.chat_session = create_chat_session()

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("kurtai'ya bir görev ver veya soru sor..."):
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("assistant"):
        try:
            response = st.session_state.chat_session.send_message(prompt)
            full_response = response.text or "Boş bir yanıt döndü, tekrar dener misin patron?"
            st.markdown(full_response)
            st.session_state.messages.append({"role": "assistant", "content": full_response})
        except RuntimeError as e:
            if "closed" in str(e).lower():
                st.session_state.chat_session = create_chat_session()
                st.warning("Bağlantı yenilendi patron, mesajını bir kez daha gönderir misin?")
            else:
                raise
        except errors.ClientError as e:
            print(f"Gemini ClientError [{e.code}]: {e.message}")
            st.error(f"İstek reddedildi (Kod: {e.code}). Ayrıntılar için Manage app -> Logs bölümüne bak.")
