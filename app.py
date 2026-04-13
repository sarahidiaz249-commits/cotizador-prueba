import streamlit as st

# Configuración de la página
st.set_page_config(page_title="Cotizador Logístico Pro", page_icon="🚛")

st.title("🚛 Cotizador de Transporte Terrestre")
st.markdown("### 6to Semestre - Comercio Internacional")

# --- 1. SELECCIÓN DE UNIDAD (Botones/Lista) ---
unidades = {
    "Camioneta 3.5 ton": {"base": 4150, "km_extra": 18.5, "cap": 3.5},
    "Camioneta 5.5 ton": {"base": 5750, "km_extra": 24.0, "cap": 5.5},
    "Camión 8 ton":      {"base": 8250, "km_extra": 30.0, "cap": 8.0},
    "Camión 16 ton":     {"base": 12750, "km_extra": 40.0, "cap": 16.0},
    "Tractocamión 30 ton": {"base": 21000, "km_extra": 50.0, "cap": 30.0},
    "Dobleremolque 60 ton":{"base": 33000, "km_extra": 75.0, "cap": 60.0}
}

tipo_u = st.selectbox("Selecciona el tipo de unidad:", list(unidades.keys()))

# --- 2. CAMPOS DE ENTRADA (Número y Texto) ---
col1, col2 = st.columns(2)
with col1:
    peso_bruto = st.number_input("Peso Bruto (kg):", min_value=0.0, step=100.0)
    volumen_m3 = st.number_input("Volumen Total (m³):", min_value=0.0, step=1.0)
with col2:
    distancia = st.number_input("Distancia Total (km):", min_value=0, step=10)
    casetas = st.number_input("Gasto en Casetas ($):", min_value=0.0, step=50.0)

# --- 3. ESTADÍAS (Botón de opción) ---
tiene_estadia = st.radio("¿Hubo estadías?", ("No", "Sí"))
dias_estadia = 0
if tiene_estadia == "Sí":
    dias_estadia = st.number_input("¿Cuántos días de estadía?", min_value=1, step=1)

# --- 4. CÁLCULO AL CLIC ---
if st.button("GENERAR COTIZACIÓN FINAL"):
    u = unidades[tipo_u]
    
    # Lógica de Peso Tasable
    peso_vol = volumen_m3 * 250
    peso_tasable = max(peso_bruto, peso_vol)
    
    # Validación de capacidad
    if (peso_bruto/1000) > u["cap"]:
        st.error(f"La carga excede las {u['cap']} toneladas de esta unidad.")
    else:
        # Cálculos operativos
        km_extras = max(0, distancia - 100)
        costo_kms = km_extras * u["km_extra"]
        costo_estadia = (u["base"] * 0.50) * dias_estadia
        
        subtotal_op = u["base"] + costo_kms + casetas + costo_estadia
        
        # Financiero
        precio_venta = subtotal_op / 0.70
        iva = precio_venta * 0.16
        retencion = precio_venta * 0.04
        total = precio_venta + iva - retencion

        # --- RESULTADO ESTÉTICO ---
        st.divider()
        st.success(f"## Total Neto: ${total:,.2f} MXN")
        
        # Desglose profesional
        col_a, col_b = st.columns(2)
        col_a.metric("Peso Tasable", f"{peso_tasable} kg")
        col_b.metric("Precio Venta (con utilidad)", f"${precio_venta:,.2f}")
        
        st.table({
            "Concepto": ["Flete Base", "Kms Extras", "Casetas", "Estadías", "IVA (16%)", "Retención (4%)"],
            "Monto": [f"${u['base']}", f"${costo_kms}", f"${casetas}", f"${costo_estadia}", f"${iva:,.2f}", f"-${retencion:,.2f}"]
        })
