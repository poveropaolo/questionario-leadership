import streamlit as st
import plotly.graph_objects as go

# Configurazione Pagina
st.set_page_config(page_title="Leadership Grid Test", page_icon="📊")

st.title("📊 Questionario P-R sulla Leadership")
st.markdown("""
Questo strumento analizza il tuo stile di leadership basandosi sull'interesse per la **Produzione (P)** e per le **Relazioni (R)**.
*Rispondi a tutte le domande per visualizzare il tuo posizionamento sulla Grid.*
""")

# Definizione Domande
domande = {
    1: "Probabilmente agirei come portavoce del gruppo",
    2: "Lascerei ai membri del gruppo completa libertà nel loro lavoro",
    3: "Incoraggerei l’uso di procedure uniformi",
    4: "Permetterei ai membri del gruppo di usare il loro criterio personale nella risoluzione dei problemi di lavoro",
    5: "Stimolerei i membri del gruppo ad un maggiore sforzo",
    6: "Lascerei che i membri del gruppo svolgessero il loro lavoro nel modo che essi ritengono più giusto",
    7: "Farei procedere il lavoro ad un ritmo sostenuto",
    8: "Lascerei che i membri del gruppo svolgessero i propri compiti in autonomia",
    9: "Gestirei i conflitti qualora si verificassero nel gruppo",
    10: "Sarei riluttante a permettere ai membri del gruppo una qualsiasi libertà d’azione",
    11: "Sarei io a decidere che cosa deve essere fatto e come deve essere fatto",
    12: "Eserciterei pressioni per fare aumentare la produzione",
    13: "Assegnerei a ciascun membro del gruppo un compito specifico",
    14: "Sarei disposto ad effettuare cambiamenti",
    15: "Programmerei il lavoro da fare",
    16: "Mi rifiuterei di dare giustificazioni e spiegazioni sul mio operato",
    17: "Cercherei di convincere gli altri che le mie proposte torneranno a loro vantaggio",
    18: "Permetterei al gruppo di gestire in autonomia il proprio ritmo di lavoro"
}

# Creazione Form
with st.form("quiz_form"):
    risposte_utente = {}
    mappa_valori = {"Sempre": "S", "Frequentemente": "F", "Raramente": "R", "Mai": "M"}
    
    col1, col2 = st.columns(2)
    
    for i, testo in domande.items():
        # Alterna le domande su due colonne per risparmiare spazio
        target_col = col1 if i % 2 != 0 else col2
        res = target_col.radio(f"**{i}.** {testo}", 
                             options=["Sempre", "Frequentemente", "Raramente", "Mai"], 
                             index=None, key=f"q{i}")
        risposte_utente[i] = mappa_valori.get(res)

    submit = st.form_submit_button("Calcola Risultato")

if submit:
    if None in risposte_utente.values():
        st.error("⚠️ Per favore, rispondi a tutte le domande prima di procedere.")
    else:
        # LOGICA DI CALCOLO
        voci_cerchiate = {1, 3, 7, 9, 10, 11, 15, 16, 17}
        voci_r = {2, 4, 5, 6, 8, 10, 14, 16, 18}
        
        p_score = 0
        r_score = 0

        for i in range(1, 19):
            punto = False
            resp = risposte_utente[i]
            if i in voci_cerchiate:
                if resp in ['R', 'M']: punto = True
            else:
                if resp in ['S', 'F']: punto = True
            
            if punto:
                if i in voci_r: r_score += 1
                else: p_score += 1

        # VISUALIZZAZIONE RISULTATI
        st.divider()
        c1, c2 = st.columns(2)
        c1.metric("Punteggio Relazioni (R)", r_score)
        c2.metric("Punteggio Produzione (P)", p_score)

        # GRAFICO INTERATTIVO
        fig = go.Figure()

        # Aggiungi aree colorate per i quadranti
        shapes = [
            dict(type="rect", x0=0, y0=4.5, x1=4.5, y1=9, fillcolor="rgba(0, 255, 0, 0.1)", line_width=0), # S3
            dict(type="rect", x0=4.5, y0=4.5, x1=9, y1=9, fillcolor="rgba(0, 0, 255, 0.1)", line_width=0), # S2
            dict(type="rect", x0=0, y0=0, x1=4.5, y1=4.5, fillcolor="rgba(128, 128, 128, 0.1)", line_width=0), # S4
            dict(type="rect", x0=4.5, y0=0, x1=9, y1=4.5, fillcolor="rgba(255, 165, 0, 0.1)", line_width=0), # S1
        ]
        
        fig.update_layout(shapes=shapes, xaxis=dict(range=[0, 9]), yaxis=dict(range=[0, 9]))
        
        # Punto Utente
        fig.add_trace(go.Scatter(x=[p_score], y=[r_score], mode='markers+text',
                                 marker=dict(size=20, color='red', line=dict(width=2, color='Black')),
                                 text=[f"TU ({p_score},{r_score})"], textposition="top center",
                                 name="La tua Leadership"))

        fig.update_layout(
            title="Posizionamento sulla Leadership Grid",
            xaxis_title="Interesse per la Produzione (P)",
            yaxis_title="Interesse per le Relazioni (R)",
            width=600, height=600
        )
        
        st.plotly_chart(fig, use_container_width=True)




