import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Configuración inicial de la página
st.set_page_config(
    page_title="ESPE - Dashboard Comercio Exterior",
    page_icon="📊",
    layout="wide"
)

# ---- LOGO Y CABECERA ----
st.title("📊 Sistema Integral de Inteligencia Comercial y Macroeconomía")
st.subheader("Universidad de las Fuerzas Armadas 'ESPE'")
st.markdown("""
**Integrantes:** Josselyn Aimacaña, Emily Córdova, Jahel Burbano, Adrian Melo, Joseph Alvear  
**Carrera:** Comercio Exterior (4to Nivel) | **NRC:** 26954  
**Docente:** Ing. Jorge Anibal Ojeda Escobar | **Fecha de entrega:** 17/07/2026
---
""")

# ---- DATOS BASE DEL PROYECTO ----
datos_fase1 = [
    {"Partida": "7108.12.00.00", "Producto": "Oro en bruto (Las demás formas)", "Valor_Unitario": 7029.08, "Clasificacion": "Ultra-Alto Valor Específico", "Sector": "Minero", "Tipo": "Extractivismo Periférico", "FOB": 91316479.71, "Peso": 12991.24},
    {"Partida": "0603.19.10.00", "Producto": "Gypsophila (Lluvia, ilusión)", "Valor_Unitario": 58.23, "Clasificacion": "Alto Valor Agregado / Nicho", "Sector": "Florícola", "Tipo": "Enclave de Especialidad", "FOB": 34101988.85, "Peso": 585667.03},
    {"Partida": "2603.00.00.00", "Producto": "Minerales de cobre y sus concentrados", "Valor_Unitario": 30.23, "Clasificacion": "Medio-Alto", "Sector": "Minero", "Tipo": "Extractivismo Periférico", "FOB": 79488726.48, "Peso": 2629719.48},
    {"Partida": "0603.19.90.90", "Producto": "Las demás flores frescas", "Valor_Unitario": 18.10, "Clasificacion": "Medio-Alto", "Sector": "Florícola", "Tipo": "Enclave de Especialidad", "FOB": 63519044.42, "Peso": 3508949.09},
    {"Partida": "0306.17.19.00", "Producto": "Camarones y langostinos (Los demás)", "Valor_Unitario": 11.25, "Clasificacion": "Medio / Procesado", "Sector": "Acuacultura", "Tipo": "Enclave de Especialidad", "FOB": 829264250.97, "Peso": 73708419.85},
    {"Partida": "0603.11.00.00", "Producto": "Rosas frescas", "Valor_Unitario": 9.23, "Clasificacion": "Medio", "Sector": "Florícola", "Tipo": "Enclave de Especialidad", "FOB": 417946959.96, "Peso": 45260714.69},
    {"Partida": "0306.17.99.90", "Producto": "Otros crustáceos (Los demás)", "Valor_Unitario": 8.30, "Clasificacion": "Medio", "Sector": "Acuacultura", "Tipo": "Enclave de Especialidad", "FOB": 57475546.13, "Peso": 6928363.55},
    {"Partida": "0306.17.11.00", "Producto": "Camarones enteros", "Valor_Unitario": 5.44, "Clasificacion": "Medio-Bajo", "Sector": "Acuacultura", "Tipo": "Enclave de Especialidad", "FOB": 76380476.51, "Peso": 14030538.77},
    {"Partida": "2616.90.10.00", "Producto": "Minerales de oro y sus concentrados", "Valor_Unitario": 3.45, "Clasificacion": "Bajo", "Sector": "Minero", "Tipo": "Extractivismo Periférico", "FOB": 45491951.02, "Peso": 13176723.49},
    {"Partida": "1801.00.19.90", "Producto": "Cacao en grano (Los demás)", "Valor_Unitario": 2.81, "Clasificacion": "Bajo", "Sector": "Cacaotero", "Tipo": "Periferia Agrícola Tradicional", "FOB": 90869753.72, "Peso": 32327152.00},
    {"Partida": "0803.90.11.10", "Producto": "Banano Orgánico Certificado", "Valor_Unitario": 1.82, "Clasificacion": "Bajo (Con Premium)", "Sector": "Bananero", "Tipo": "Enclave de Especialidad", "FOB": 62029278.47, "Peso": 34135029.15},
    {"Partida": "0803.90.11.90", "Producto": "Bananos o plátanos frescos (Los demás)", "Valor_Unitario": 1.01, "Clasificacion": "Bajo", "Sector": "Bananero", "Tipo": "Periferia Agrícola Tradicional", "FOB": 281395189.50, "Peso": 277283032.71},
    {"Partida": "2709.00.00.00", "Producto": "Aceites crudos de petróleo", "Valor_Unitario": 0.49, "Clasificacion": "Ultra-Bajo", "Sector": "Petrolero", "Tipo": "Extractivismo Periférico", "FOB": 782882983.81, "Peso": 1607062180.90},
    {"Partida": "2710.19.22.00", "Producto": "Fueloils (Fuel oil)", "Valor_Unitario": 0.29, "Clasificacion": "Ultra-Bajo", "Sector": "Petrolero", "Tipo": "Extractivismo Periférico", "FOB": 97333824.17, "Peso": 331629970.00}
]

df = pd.DataFrame(datos_fase1)

# ---- NAVEGACIÓN POR PESTAÑAS ----
tab_macro, tab_glocal, tab_priorizacion = st.tabs([
    "📈 Caso 3: Enfoque Macro y Centro-Periferia",
    "🌍 Caso 2: Transculturación y Glocalización",
    "🎯 Caso 1: Inteligencia Comercial y Portafolio"
])

# ==========================================
# PESTAÑA 1: CASO 3 - INFORME MACROECONÓMICO
# ==========================================
with tab_macro:
    st.header("Análisis Estructural y Trampa de la Periferia")
    st.markdown("Estudio del Deterioro de los Términos de Intercambio (DTI) y dependencia del modelo primario.")
    
    # KPIs macro
    m1, m2, m3 = st.columns(3)
    m1.metric("Dependencia No Renovable (Extractiva)", "58.50%", "Nivel: CRÍTICO")
    m2.metric("Periferia Agrícola Tradicional", "28.25%", "Nivel: ALTO")
    m3.metric("Bienes de Especialidad (Ruptura)", "13.25%", "Nivel: MODERADO")
    
    st.markdown("---")
    
    # Gráfico de Disparidad Física (Masa vs FOB)
    st.subheader("⚖️ El Desafío del Peso: Eficiencia del Valor Capturado")
    col_g1, col_g2 = st.columns(2)
    
    with col_g1:
        fig_peso = px.bar(df.sort_values(by="Peso", ascending=False), x="Sector", y="Peso", color="Tipo",
                          title="Volumen Físico Movilizado por Sector (Masa en KG)", labels={"Peso": "Masa Total (KG)"})
        st.plotly_chart(fig_peso, use_container_width=True)
        
    with col_g2:
        fig_fob = px.bar(df.sort_values(by="FOB", ascending=False), x="Sector", y="FOB", color="Tipo",
                         title="Retorno Económico Capturado por Sector (Valor FOB USD)", labels={"FOB": "Valor FOB (USD)"})
        st.plotly_chart(fig_fob, use_container_width=True)

    st.error("**Alerta de Ineficiencia Estructural:** El sector hidrocarburífero y minero requiere mover más de 1,600 millones de kilogramos de recursos no renovables para generar una corriente de divisas que la Acuacultura de valor agregado equilibra con apenas una fracción de masa física.")

    # Estrategias de Escalamiento Industrial
    st.markdown("---")
    st.subheader("⚙️ Propuestas de Escalamiento Industrial (Industrial Upgrading)")
    
    c1, c2 = st.columns(2)
    with c1:
        st.info("### 🍫 Cadena del Cacao\n**De Cacao en Grano a Coberturas y Licor:** Implementar aranceles mixtos progresivos a la materia prima en bruto e incentivos fiscales (drawback ampliado) para retener el 85% del valor final capturado actualmente en los centros del Norte global.")
    with c2:
        st.info("### ⚡ Cadena del Cobre\n**De Concentrado Bruto a Cátodos Metálicos:** Exigir por decreto cuotas de refinamiento nacional obligatorio (meta 2028) mediante una APP para fundiciones electrolíticas, reduciendo el flete marítimo ineficiente por lodo e impurezas.")

# ==========================================
# PESTAÑA 2: CASO 2 - TRANSCULTURACIÓN Y GLOCALIZACIÓN
# ==========================================
with tab_glocal:
    st.header("Estrategias de Inserción Transcultural Planetaria")
    st.markdown("Mapeo semiótico y tácticas de glocalización para romper los commodities tradicionales.")
    
    # Selector de País para Perfil Cultural
    pais = st.selectbox("Selecciona un mercado estratégico para evaluar su perfil sociocultural:", ["Japón", "Estados Unidos", "Alemania", "Corea del Sur (Seúl)"])
    
    if pais == "Japón":
        st.subheader("🇯🇵 Japón: Matriz de Alta Cohesión, Estética Sutil y Ritualismo")
        st.markdown("""
        * **Asimilación:** El *Camarón Entero* se integra de manera nativa e inmediata en canales premium gracias a la cultura del sashimi y caldos Dashi (donde la cabeza concentra el Umami).
        * **Hibridación:** La *Gypsophila* es reinterpretada bajo los principios del Ikebana y Wabi-Sabi en cafeterías urbanas minimalistas de Tokio.
        * **Resistencia:** Las *Rosas Frescas de botón gigante* rompen la armonía de los hogares promedio con espacios reducidos.
        """)
    elif pais == "Estados Unidos":
        st.subheader("🇺🇸 Estados Unidos: Epicentro de Hibridación, Diásporas y Consumo Líquido")
        st.markdown("""
        * **Asimilación:** El *Banano Orgánico* actúa como snack funcional diario masivo para las subculturas de bienestar (Wellness).
        * **Hibridación:** Las diásporas asiáticas masivas impulsan fenómenos de co-creación como el *Viet-Cajun Seafood Boil* usando el camarón entero.
        * **Resistencia:** Etnocentrismo visual en el consumidor anglosajón tradicional ante proteínas que conserven cabeza y ojos (prefieren colas procesadas).
        """)
    elif pais == "Alemania":
        st.subheader("🇩🇪 Alemania: Matriz de Sostenibilidad Radical y Biocentrismo Hiper-Regulado")
        st.markdown("""
        * **Asimilación:** El *Banano Orgánico* es asumido como estándar básico ético no negociable en cadenas de descuento (Aldi/Lidl).
        * **Hibridación:** Movimiento *Bean-to-Bar* fusiona el cacao fino de aroma con adiciones locales (sal del Báltico o cerveza artesanal).
        * **Resistencia:** Rechazo ideológico e inmediato a flores o cultivos importados sin sellos Fairtrade o de carbono neutral.
        """)
    elif pais == "Corea del Sur (Seúl)":
        st.subheader("🇰🇷 Plan de Glocalización en Seúl (Tribus Estéticas y Lujo Consciente)")
        col_k1, col_k2 = st.columns(2)
        with col_k1:
            st.success("#### ☁️ Gypsophila: 'Cloud from the Andes'\n* **Rediseño:** Teñido en origen con tonos pastel (rosa cuarzo, azul sereno) y empaque de papel kraft minimalista.\n* **Digitalización:** Inclusión de etiquetas inteligentes con chip NFC que desbloquean filtros estéticos exclusivos para Instagram o TikTok.")
        with col_k2:
            st.success("#### 📜 Cacao en Grano: 'The 5,000-Year Ancestral Secret'\n* **Rediseño:** Formato de barra rígida tipo libro de arte con iconografía Mayo-Chinchipe y Chorrera.\n* **Canales:** Integración exclusiva en tiendas pop-up de ultra-lujo (Shinsegae) y ecosistema de regalos corporativos de KakaoTalk Gifts.")

# ==========================================
# PESTAÑA 3: CASO 1 - DIAGNÓSTICO Y PRIORIZACIÓN
# ==========================================
with tab_priorizacion:
    st.header("Diagnóstico de Competitividad de Inteligencia Comercial")
    
    # Gráfico de Densidad Económica (FOB / KG)
    st.subheader("🔍 Análisis de Valor Unitario (Precio Promedio FOB por Kilogramo)")
    fig_bar_val = px.bar(
        df.sort_values(by="Valor_Unitario", ascending=False),
        x="Producto", y="Valor_Unitario", color="Sector",
        text_auto='.2f', title="Precio Promedio FOB por Kilogramo",
        labels={"Valor_Unitario": "USD por Kilogramo"},
        log_y=True # Usamos escala logarítmica por la diferencia extrema del oro
    )
    st.plotly_chart(fig_bar_val, use_container_width=True)
    
    # Cuadro Comparativo Integrado
    st.subheader("📋 Matriz Multicriterio de Selección y Priorización de Mercados")
    
    matrix_data = [
        {"Sector Madre": "Florícola", "Partida Clave": "0603.11.00.00 / 0603.19.10.00", "Destino Seleccionado": "Estados Unidos (Hub Miami)", "Barreras (B.A.)": 5, "Logística (LOG)": 5, "Mercado (MKT)": 5, "Puntaje Total": "5.0 / 5.0", "Prioridad": "CRÍTICA / INMEDIATA"},
        {"Sector Madre": "Acuacultura", "Partida Clave": "0306.17.19.00 (Procesado)", "Destino Seleccionado": "China (Shanghái / Guangzhou)", "Barreras (B.A.)": 5, "Logística (LOG)": 3, "Mercado (MKT)": 5, "Puntaje Total": "4.3 / 5.0", "Prioridad": "ALTA / VOLUMEN"},
        {"Sector Madre": "Florícola", "Partida Clave": "0603.11.00.00 (Rosas)", "Destino Seleccionado": "Unión Europea (Hub Ámsterdam)", "Barreras (B.A.)": 5, "Logística (LOG)": 3, "Mercado (MKT)": 4, "Puntaje Total": "4.0 / 5.0", "Prioridad": "ALTA / VALOR"},
        {"Sector Madre": "Acuacultura", "Partida Clave": "0306.17.11.00 (Entero)", "Destino Seleccionado": "Unión Europea (España / Francia)", "Barreras (B.A.)": 5, "Logística (LOG)": 4, "Mercado (MKT)": 3, "Puntaje Total": "4.0 / 5.0", "Prioridad": "MEDIA-ALTA"},
        {"Sector Madre": "Cacaotero", "Partida Clave": "1801.00.19.90 (Grano)", "Destino Seleccionado": "Unión Europea (Alemania / Bélgica)", "Barreras (B.A.)": 5, "Logística (LOG)": 3, "Mercado (MKT)": 4, "Puntaje Total": "4.0 / 5.0", "Prioridad": "MEDIA-ALTA"}
    ]
    st.table(pd.DataFrame(matrix_data))
    
    # Insights y diferenciación clave (Caso Banano Orgánico)
    st.warning("**Respuesta Estratégica (PROECUADOR):** Para maximizar los márgenes del Banano Orgánico ($1.82/KG vs $1.01/KG convencional), los esfuerzos de promoción deben abandonar los canales de precio bajo (como Rusia) y concentrarse al 100% en los bloques de la UE y América del Norte, donde las regulaciones amparan el premium pricing.")