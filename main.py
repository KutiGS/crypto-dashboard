import streamlit as st
import requests
import time

# Titel der Webseite
st.title("💰 Mein Krypto-Dashboard")
st.write("Hier tracken wir Preise in Echtzeit.")

# Ein Eingabefeld für den Nutzer
coin_id = st.text_input("Welchen Coin suchen? (z.B. bitcoin, ethereum, solana)", "bitcoin")

if st.button("Preis prüfen"):
    try:
        url = f"https://api.coingecko.com/api/v3/simple/price?ids={coin_id}&vs_currencies=eur"
        response = requests.get(url)
        data = response.json()
        
        # Den Preis auslesen
        price = data[coin_id]['eur']
        
        # Groß auf dem Bildschirm anzeigen
        st.metric(label=f"Aktueller {coin_id}-Preis", value=f"{price} €")
        st.success(f"Daten erfolgreich geladen!")
        
    except Exception as e:
        st.error("Coin nicht gefunden! Bitte Schreibweise prüfen (kleingeschrieben).")