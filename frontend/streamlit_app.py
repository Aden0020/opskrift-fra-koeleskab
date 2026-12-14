import os

import requests
import streamlit as st

# Lokalt peger den på backend på localhost; i Docker sætter compose den til
# "http://backend:5050/api", hvor "backend" er servicenavnet på det interne netværk.
API_URL = os.environ.get("API_URL", "http://127.0.0.1:5050/api")

st.set_page_config(page_title="Opskrift fra køleskabet", page_icon="🥘")
st.title("🥘 Opskrift fra køleskabet")

if "suggested_recipes" not in st.session_state:
    st.session_state["suggested_recipes"] = []

tab_suggest, tab_favorites = st.tabs(["Find opskrift", "Mine favoritter"])

with tab_suggest:
    st.write("Skriv de ingredienser du har derhjemme, adskilt af komma.")
    ingredients_input = st.text_input("Ingredienser", placeholder="æg, mel, mælk")

    if st.button("Foreslå opskrifter"):
        ingredients = [item.strip() for item in ingredients_input.split(",") if item.strip()]

        if not ingredients:
            st.warning("Skriv mindst én ingrediens.")
        else:
            with st.spinner("Finder opskrifter..."):
                try:
                    response = requests.post(
                        f"{API_URL}/recipes/suggest", json={"ingredients": ingredients}, timeout=30
                    )
                except requests.RequestException:
                    st.error(f"Kunne ikke kontakte backend på {API_URL}. Kører den?")
                    response = None

            if response is not None:
                if response.status_code != 200:
                    st.error(response.json().get("error", "Noget gik galt."))
                else:
                    st.session_state["suggested_recipes"] = response.json()["recipes"]

    for index, recipe in enumerate(st.session_state["suggested_recipes"]):
        with st.expander(recipe["title"]):
            missing = ", ".join(recipe["ingredients_missing"]) or "Intet!"
            st.write(f"**Mangler:** {missing}")
            st.write("**Fremgangsmåde:**")
            for step_number, step in enumerate(recipe["instructions"], start=1):
                st.write(f"{step_number}. {step}")

            if st.button("⭐ Gem som favorit", key=f"save_{index}"):
                requests.post(f"{API_URL}/favorites", json=recipe, timeout=10)
                st.success("Gemt som favorit!")

with tab_favorites:
    try:
        response = requests.get(f"{API_URL}/favorites", timeout=10)
        favorites = response.json().get("favorites", []) if response.status_code == 200 else []
    except requests.RequestException:
        st.error(f"Kunne ikke kontakte backend på {API_URL}. Kører den?")
        favorites = []

    if not favorites:
        st.info("Du har ingen favoritter endnu.")

    for favorite in favorites:
        with st.expander(favorite["title"]):
            st.write("**Fremgangsmåde:**")
            for step_number, step in enumerate(favorite["instructions"], start=1):
                st.write(f"{step_number}. {step}")

            if st.button("🗑️ Slet favorit", key=f"delete_{favorite['id']}"):
                requests.delete(f"{API_URL}/favorites/{favorite['id']}", timeout=10)
                st.rerun()
