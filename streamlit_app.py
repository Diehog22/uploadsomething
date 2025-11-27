import streamlit as st
from pathlib import Path
from datetime import datetime
import uuid
from PIL import Image
import utils

utils.init_db()
UPLOADS = Path("uploads")
UPLOADS.mkdir(exist_ok=True)

st.set_page_config(page_title="Comentarios y Fotos", page_icon="🗨️📷", layout="centered")

st.markdown(
    """
    <style>
    .stApp { background-color: #000000; }
    .fluor { color: #39FF14; font-weight: 600; }
    .card { background: rgba(255,255,255,0.03); padding: 12px; border-radius: 10px; margin-bottom: 10px; }
    img.uploaded { max-width: 100%; border-radius: 8px; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("Comentarios y Fotos")
st.write("Deja un comentario y, si quieres, sube una foto.")

with st.form("comment_form"):
    username = st.text_input("Nombre (opcional)")
    message = st.text_area("Tu comentario", max_chars=1000)
    image = st.file_uploader("Subir foto (opcional)", type=["png", "jpg", "jpeg"], accept_multiple_files=False)
    submitted = st.form_submit_button("Enviar comentario")

if submitted:
    if not message or message.strip() == "":
        st.warning("Por favor escribe un comentario antes de enviar.")
    else:
        saved_path = None
        if image is not None:
            ext = Path(image.name).suffix.lower()
            filename = f"{datetime.utcnow().strftime('%Y%m%d%H%M%S')}_{uuid.uuid4().hex}{ext}"
            dest = UPLOADS / filename
            try:
                img = Image.open(image)
                img.save(dest)
                saved_path = str(dest)
            except Exception as e:
                st.error(f"Error guardando la imagen: {e}")

        utils.add_comment(username if username.strip() else None, message.strip(), saved_path)
        st.success("Comentario guardado ✅")

st.markdown("---")
st.header("Comentarios recientes")
comments = utils.list_comments(limit=200)

if not comments:
    st.info("No hay comentarios todavía. Sé el primero!")
else:
    for c in comments:
        user = c.get("username") or "Anónimo"
        msg = c.get("message")
        img_path = c.get("image_path")
        created = c.get("created_at")

        st.markdown(f"<div class='card'> <div class='fluor'>🖊️ {user} — <small style='color:#a0a0a0'>{created}</small></div> <p>{msg}</p>", unsafe_allow_html=True)
        if img_path:
            try:
                img = Image.open(img_path)
                st.image(img, caption=f"Foto de {user}", use_column_width=True)
            except Exception as e:
                st.text(f"Imagen no disponible: {e}")
        st.markdown("</div>", unsafe_allow_html=True)
