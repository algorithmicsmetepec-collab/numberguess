import streamlit as st
import random

st.set_page_config(page_title="Mago de los Números", page_icon="⭐", layout="centered")

# Estilos visuales
st.markdown("""
<style>
    .title { text-align: center; color: #a855f7; font-weight: bold; font-size: 38px;}
    .subtitle { text-align: center; color: #cbd5e1; font-size: 16px; margin-bottom: 20px;}
    .question { text-align: center; color: #f8fafc; font-size: 26px; font-weight: bold; margin: 15px 0;}
    .numbers-box {
        font-size: 24px; font-weight: bold; background-color: #1e293b; color: #38bdf8;
        border: 2px solid #334155; border-radius: 15px; padding: 30px; margin: 20px 0;
        text-align: center; line-height: 1.5;
    }
    .big-number { font-size: 100px; color: #fbbf24; text-align: center; font-weight: bold; text-shadow: 0px 0px 20px rgba(251, 191, 36, 0.5); }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="title">⭐ Mago de los Números ⭐</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Piensa un número del 1 al 100. Contesta correctamente y leeré tu mente.</div>', unsafe_allow_html=True)

# Variables globales para guardar el avance en Streamlit
if 'candidates' not in st.session_state:
    st.session_state.candidates = list(range(1, 101))
if 'shown_numbers' not in st.session_state:
    st.session_state.shown_numbers = []
if 'game_over' not in st.session_state:
    st.session_state.game_over = False

def restart_game():
    st.session_state.candidates = list(range(1, 101))
    st.session_state.shown_numbers = []
    st.session_state.game_over = False
    
def select_numbers():
    # Solo seleccionamos si no hay números en pantalla y si no hemos terminado de adivinar
    if not st.session_state.shown_numbers and len(st.session_state.candidates) > 1:
        cands = list(st.session_state.candidates)
        # Barajamos para que parezca acto de magia real aleatorio antes de cortar
        random.shuffle(cands)
        mitad = len(cands) // 2
        st.session_state.shown_numbers = cands[:mitad]

def answer(yes):
    # Función que se activa al presionar un botón
    if yes:
        st.session_state.candidates = st.session_state.shown_numbers
    else:
        st.session_state.candidates = [x for x in st.session_state.candidates if x not in st.session_state.shown_numbers]
    st.session_state.shown_numbers = []

# MÁQUINA DE ESTADOS (FLUJO DE PANTALLA)
if len(st.session_state.candidates) == 1:
    st.session_state.game_over = True
    st.markdown('<div class="question">🔮 ¡He leído tu mente! Tu número es el:</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="big-number">{st.session_state.candidates[0]}</div>', unsafe_allow_html=True)
    st.button("🔄 Jugar de nuevo", on_click=restart_game, use_container_width=True)
    
elif len(st.session_state.candidates) == 0:
    st.session_state.game_over = True
    st.error("🤔 Mmmm... algo no cuadra. Te has contradicho o has mentido en alguna pregunta. ¡La magia requiere sinceridad!")
    st.button("🔄 Jugar de nuevo", on_click=restart_game, use_container_width=True)

else:
    # Preparar siguientes números
    select_numbers()
    num_str = " &nbsp;-&nbsp; ".join(str(n) for n in sorted(st.session_state.shown_numbers))
    
    st.markdown('<div class="question">De los posibles números que quedan... ¿Está el tuyo aquí?</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="numbers-box">{num_str}</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.button("¡Sí!", on_click=answer, args=(True,), use_container_width=True, type="primary")
    with col2:
        st.button("No", on_click=answer, args=(False,), use_container_width=True)
