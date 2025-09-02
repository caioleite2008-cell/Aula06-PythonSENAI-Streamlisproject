import streamlit as st

# Configurações da página
st.set_page_config(page_title="Painel de Estudos", layout="centered")

# Título
st.title("📚 Painel de Estudos")

st.markdown("Registre aqui suas atividades diárias de estudo e receba recomendações personalizadas.")

# --- Entradas do usuário ---
st.header("🎯 Registro do Dia")

horas_estudo = st.slider("Quantas horas você estudou hoje?", 0.0, 12.0, 1.0, step=0.5)
pausas = st.slider("Quantas pausas você fez?", 0, 10, 1)
atividade = st.selectbox("Qual foi o tipo de atividade principal?", ["Leitura", "Exercícios", "Revisão"])

# --- Métricas ---
st.subheader("📊 Métricas do Dia")
col1, col2, col3 = st.columns(3)

col1.metric("Horas de Estudo", f"{horas_estudo} h")
col2.metric("Número de Pausas", f"{pausas}")
col3.metric("Atividade", atividade)

# --- Avaliações Personalizadas ---
st.subheader("🧠 Avaliação do Desempenho")

col_a, col_b, col_c = st.columns(3)

# Mensagem sobre horas de estudo
with col_a:
    if horas_estudo >= 4:
        st.success("Bom trabalho! ")
        st.write("Você estudou por bastante tempo hoje.")
    elif horas_estudo >= 2:
        st.info("Nada mal! ")
        st.write("Considere aumentar um pouco seu tempo amanhã.")
    else:
        st.warning("Pouco estudo hoje. ")
        st.write("Tente dedicar mais tempo se possível.")

# Mensagem sobre pausas
with col_b:
    if 2 <= pausas <= 5:
        st.success("Pausas bem distribuídas! ⏸️")
    elif pausas == 0:
        st.error("Nenhuma pausa? 😟")
        st.write("Lembre-se de fazer pequenas pausas para descansar o cérebro.")
    else:
        st.warning("Cuidado com pausas em excesso. 💤")

# Mensagem sobre tipo de atividade
with col_c:
    if atividade == "Leitura":
        st.info("Leitura fortalece a base. 📖")
    elif atividade == "Exercícios":
        st.info("Exercitar é essencial! 📝")
    else:
        st.info("Revisar fixa o conteúdo. 🔁")

# --- Dicas de Estudo ---
with st.expander("💡 Dicas de Estudo"):
    st.markdown("""
    - **Use a técnica Pomodoro:** 25 minutos de foco + 5 minutos de pausa.
    - **Varie suas atividades:** Leitura, escrita, revisão e testes.
    - **Evite distrações:** Deixe o celular longe ou em modo avião.
    - **Durma bem:** Um cérebro descansado aprende melhor.
    - **Revise frequentemente:** Repetição espaçada ajuda na memorização.
    """)

# --- Rodapé ---
st.markdown("---")
st.markdown("Feito com ❤️ usando Streamlit | © 2025 Painel de Estudos")
