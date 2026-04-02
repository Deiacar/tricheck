import streamlit as st

st.set_page_config(page_title="TriCheck", page_icon="🔺")

st.title("🔺 TriCheck")
st.write("Classificador de Triângulos")

A = st.number_input("Lado A", min_value=0)
B = st.number_input("Lado B", min_value=0)
C = st.number_input("Lado C", min_value=0)

if st.button("Classificar"):
    if (A > 0 and B > 0 and C > 0) and (A + B > C and A + C > B and B + C > A):

        if A == B == C:
            st.success("Equilátero")
        elif A != B and A != C and B != C:
            st.success("Escaleno")
        else:
            st.success("Isósceles")
    else:
        st.error("Não é triângulo")
