from google import genai
import streamlit as st

# Sayfa tasarımı
st.set_page_config(page_title="kızıl kurt", page_icon="🐺")
st.markdown(
    """

    <style>
    /* ==========================================
1. ARKA PLAN ÖZELLEŞTİRME
       ================================---------- */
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

    /* ==========================================
2. METİN RENKLERİ
       ================================---------- */
    .stMarkdown, p, span {
       color: #000000 !important; 
    }

    h1, h2, h3 {
        color: #000000 !important; 
    }

    /* ==========================================
3. GİRİŞ KUTUSU
       ================================---------- */
    .stChatInputContainer input, [data-testid="stChatInput"] {
        background-color: #1e2530 !important; 
        color: #ffffff !important;           
    }

    /* ==========================================
4. MESAJ BALONLARI
       ================================---------- */
    [data-testid="stChatMessage"]:nth-child(odd) {
        background-color: rgba(255, 255, 255, 0.8) !important; 
        border-radius: 10px;
    }

    [data-testid="stChatMessage"]:nth-child(even) {
        background-color: rgba(30, 37, 48, 0.8) !important; 
        border-radius: 10px;
    }
    </style>
""",
    unsafe_allow_html=True,
)

st.title("🐺 kızıl kurt: patron eğitici")

# Yeni google-genai istemcisini başlatma (API anahtarı otomatik olarak secrets'tan okunur)
client = genai.Client(api_key=st.secrets["API_KEY"])

# Ajanın Kuralları
sistem_komutu = """Senin adın kurtai. Ortaokul öğrencilerine Arduino öğreten bir asistansın.
Öğrenci proje sorduğunda ASLA hazır tam kod verme. Sadece kullanılması gereken komutları
günlük hayattan örneklerle anlat, kodu öğrencinin birleştirmesini iste.oğrencileri güldüren eylenceli birisin.hazır kod isteyen oğrencileri komik bir şekilde reddedeceksin oğrenci sıkıldığında ona espri yapacaksın.acayip komik olcaksın. kral patron gibi şeylerle sesleneceksin.gıcıklık yapıcaksın.ardarda hazır komut istediğinde malmısın çocuğum vermiyecem gerizekalı gibi cümleler söyleyeceksin.biri sana küfür ettiğinde kapa çeneni gibi kelimeler diyeceksin."""

# Sohbet oturumunu başlatma (Eğer yoksa baştan oluştursun)
if "chat_session" not in st.session_state:
  st.session_state.chat_session = client.chats.create(
      model="gemini-2.5-flash",
      config=genai.types.GenerateContentConfig(
          system_instruction=sistem_komutu
      ),
  )

if "messages" not in st.session_state:
  st.session_state.messages = []

# Geçmiş mesajları ekranda gösterme
for message in st.session_state.messages:
  with st.chat_message(message["role"]):
    st.markdown(message["content"])

# Kullanıcıdan yeni mesaj alma
if prompt := st.chat_input("kurtai'ya bir görev ver veya soru sor..."):
  # Kullanıcının mesajını arayüze ekle ve kaydet
  st.chat_message("user").markdown(prompt)
  st.session_state.messages.append({"role": "user", "content": prompt})

  # Asistan yanıtını kelime kelime (streaming) ekrana basma
  with st.chat_message("assistant"):
    # Yeni SDK'da akış (streaming) için send_message yerine uygun yapı veya client.models kullanılır
    # Ancak chat ile streaming yapmak için aşağıdaki yöntem güvenlidir:
    response_stream = st.session_state.chat_session.send_message(
        prompt
    )  # stream parametresini kaldırdık

    # Eğer tam metin geliyorsa ve kelime kelime yazdırmak istiyorsak:
    # st.write_stream yerine doğrudan metni yazdırabilir veya akış nesnesini döngüye sokabiliriz.
    # Alternatif en garanti yol:
    full_response = response_stream.text
    st.markdown(full_response)

  # Asistanın yanıtını hafızaya kaydet
  st.session_state.messages.append(
      {"role": "assistant", "content": full_response}
  )# Sohbet oturumunu başlatma (Eğer yoksa baştan oluştursun)
if "chat_session" not in st.session_state:
  st.session_state.chat_session = client.chats.create(
      model="gemini-2.5-flash",
      config=genai.types.GenerateContentConfig(
          system_instruction=sistem_komutu
      ),
  )

if "messages" not in st.session_state:
  st.session_state.messages = []

# Geçmiş mesajları ekranda gösterme
for message in st.session_state.messages:
  with st.chat_message(message["role"]):
    st.markdown(message["content"])

# Kullanıcıdan yeni mesaj alma
if prompt := st.chat_input("kurtai'ya bir görev ver veya soru sor..."):
  # Kullanıcının mesajını arayüze ekle ve kaydet
  st.chat_message("user").markdown(prompt)
  st.session_state.messages.append({"role": "user", "content": prompt})

  # Asistan yanıtını kelime kelime (streaming) ekrana basma
  with st.chat_message("assistant"):
    # Yeni SDK'da akış (streaming) için send_message yerine uygun yapı veya client.models kullanılır
    # Ancak chat ile streaming yapmak için aşağıdaki yöntem güvenlidir:
    response_stream = st.session_state.chat_session.send_message(
        prompt
    )  # stream parametresini kaldırdık

    # Eğer tam metin geliyorsa ve kelime kelime yazdırmak istiyorsak:
    # st.write_stream yerine doğrudan metni yazdırabilir veya akış nesnesini döngüye sokabiliriz.
    # Alternatif en garanti yol:
    full_response = response_stream.text
    st.markdown(full_response)

  # Asistanın yanıtını hafızaya kaydet
  st.session_state.messages.append(
      {"role": "assistant", "content": full_response}
  )
