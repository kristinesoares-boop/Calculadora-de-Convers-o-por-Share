import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# Configuração da página
st.set_page_config(
    page_title="🧮 Calculadora de Conversão por Share",
    page_icon="🧮",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS CUSTOMIZADO COM AS CORES ESPECIFICADAS
st.markdown("""
<style>
    /* Importar fonte moderna */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* Variáveis de cor */
    :root {
        --primary-color: #6a032e;      /* Vermelho bordô */
        --secondary-color: #91f5cd;    /* Verde menta - CORRIGIDO */
        --bg-light: #f8f9fa;
        --text-dark: #2c3e50;
        --gradient-primary: linear-gradient(135deg, #6a032e 0%, #8b1538 100%);
        --gradient-secondary: linear-gradient(135deg, #91f5cd 0%, #7de3b8 100%);
        --shadow-primary: 0 4px 15px rgba(106, 3, 46, 0.2);
        --shadow-secondary: 0 4px 15px rgba(145, 245, 205, 0.3);
    }
    
    /* Fonte principal */
    html, body, [class*="css"] {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    /* Título principal personalizado */
    .main-header {
        background: var(--gradient-primary);
        color: white;
        padding: 2rem 1rem;
        border-radius: 15px;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: var(--shadow-primary);
        border-left: 5px solid var(--secondary-color);
    }
    
    .main-header h1 {
        font-size: 2.8rem;
        font-weight: 700;
        margin: 0;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    
    .main-header p {
        font-size: 1.1rem;
        margin: 0.5rem 0 0 0;
        opacity: 0.9;
        font-weight: 400;
    }
    
    /* Cards de métricas */
    .metric-card-primary {
        background: var(--gradient-secondary);
        padding: 1.5rem;
        border-radius: 12px;
        border-left: 4px solid var(--primary-color);
        box-shadow: var(--shadow-secondary);
        margin: 0.5rem 0;
        color: var(--text-dark);
        font-weight: 600;
    }
    
    .metric-card-success {
        background: linear-gradient(135deg, #d4edda 0%, var(--secondary-color) 100%);
        padding: 1.5rem;
        border-radius: 12px;
        border: 2px solid var(--primary-color);
        box-shadow: var(--shadow-primary);
        color: var(--primary-color);
        font-weight: 600;
    }
    
    .metric-card-warning {
        background: linear-gradient(135deg, #fff3cd 0%, #ffeaa7 100%);
        padding: 1.5rem;
        border-radius: 12px;
        border-left: 4px solid #e17055;
        box-shadow: 0 4px 15px rgba(225, 112, 85, 0.2);
        color: #d63031;
        font-weight: 600;
    }
    
    /* Sidebar customizada */
    .css-1d391kg {
        background: var(--gradient-secondary);
        border-right: 3px solid var(--primary-color);
    }
    
    /* Cabeçalhos da sidebar */
    .sidebar-header {
        background: var(--primary-color);
        color: white;
        padding: 1rem;
        border-radius: 8px;
        margin: 1rem 0;
        text-align: center;
        font-weight: 600;
        box-shadow: var(--shadow-primary);
    }
    
    /* Botões principais */
    .stButton > button {
        background: var(--gradient-primary) !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 0.75rem 1.5rem !important;
        font-weight: 600 !important;
        font-size: 1rem !important;
        transition: all 0.3s ease !important;
        box-shadow: var(--shadow-primary) !important;
        border-left: 3px solid var(--secondary-color) !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(106, 3, 46, 0.3) !important;
        background: linear-gradient(135deg, #8b1538 0%, #6a032e 100%) !important;
    }
    
    /* Botão primário especial */
    .primary-button button {
        background: var(--gradient-secondary) !important;
        color: var(--primary-color) !important;
        border: 2px solid var(--primary-color) !important;
        font-weight: 700 !important;
        font-size: 1.1rem !important;
        box-shadow: var(--shadow-secondary) !important;
    }
    
    .primary-button button:hover {
        background: var(--primary-color) !important;
        color: white !important;
        border: 2px solid var(--secondary-color) !important;
    }
    
    /* Selectbox personalizada */
    .stSelectbox > div > div {
        background: white;
        border: 2px solid var(--secondary-color);
        border-radius: 8px;
        color: var(--primary-color);
        font-weight: 500;
    }
    
    /* Sliders */
    .stSlider > div > div > div {
        background: var(--secondary-color);
    }
    
    .stSlider > div > div > div > div {
        background: var(--primary-color) !important;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: var(--bg-light);
        border-radius: 10px;
        padding: 5px;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: white;
        color: var(--primary-color);
        border: 2px solid transparent;
        border-radius: 8px;
        font-weight: 600;
        padding: 0.75rem 1.5rem;
    }
    
    .stTabs [aria-selected="true"] {
        background: var(--gradient-primary) !important;
        color: white !important;
        border: 2px solid var(--secondary-color) !important;
        box-shadow: var(--shadow-primary);
    }
    
    /* Alertas personalizados */
    .stAlert {
        border-radius: 10px;
        border-left: 4px solid var(--primary-color);
    }
    
    .stSuccess {
        background: var(--gradient-secondary) !important;
        color: var(--primary-color) !important;
        border-left: 4px solid var(--primary-color) !important;
    }
    
    .stWarning {
        border-left: 4px solid #e17055 !important;
    }
    
    .stInfo {
        background: linear-gradient(135deg, #e3f2fd 0%, var(--secondary-color) 100%) !important;
        color: var(--primary-color) !important;
        border-left: 4px solid var(--primary-color) !important;
    }
    
    /* Métricas Streamlit */
    [data-testid="metric-container"] {
        background: var(--gradient-secondary);
        border: 2px solid var(--primary-color);
        padding: 1rem;
        border-radius: 12px;
        box-shadow: var(--shadow-secondary);
    }
    
    [data-testid="metric-container"] > div {
        color: var(--primary-color) !important;
        font-weight: 600 !important;
    }
    
    /* DataFrame */
    .stDataFrame {
        border: 2px solid var(--secondary-color);
        border-radius: 10px;
        overflow: hidden;
    }
    
    /* Preview box personalizada */
    .preview-box {
        background: var(--gradient-secondary);
        border: 2px solid var(--primary-color);
        border-radius: 10px;
        padding: 1rem;
        margin: 1rem 0;
        color: var(--primary-color);
        font-weight: 500;
    }
    
    .preview-title {
        color: var(--primary-color);
        font-weight: 700;
        font-size: 1.1rem;
        margin-bottom: 0.5rem;
    }
    
    /* Cards de análise */
    .analysis-card {
        background: white;
        border: 2px solid var(--secondary-color);
        border-radius: 12px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: var(--shadow-secondary);
        border-left: 4px solid var(--primary-color);
    }
    
    .analysis-card h4 {
        color: var(--primary-color);
        font-weight: 700;
        margin-bottom: 1rem;
    }
    
    /* Gradiente de fundo sutil */
    .main .block-container {
        background: linear-gradient(180deg, #fefefe 0%, #f8fffe 100%);
        padding-top: 2rem;
    }
    
    /* Esconder elementos do Streamlit */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    .stDeployButton {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    """Carrega os dados da planilha"""
    data = {
        'card_type': ['CREDIT', 'DEBIT', 'DIGITAL_WALLET', 'VOUCHER', 'OTHER_VOUCHER', 
                     'MEAL_VOUCHER', 'PIX', 'FOOD_VOUCHER', 'BANK_PAY', 'BILLET', 'CASH'],
        'sum_qtd_total': [31901397, 6163445, 12226407, 462, 278909, 3433543, 
                         33506420, 18824, 9695280, 7073, 552716],
        'sum_autorizadas': [29323345, 5491505, 11214274, 27, 277273, 2971730, 
                           31389246, 18693, 8585603, 3179, 552716]
    }
    
    df = pd.DataFrame(data)
    df['conversao'] = df['sum_autorizadas'] / df['sum_qtd_total']
    df['share_atual'] = df['sum_qtd_total'] / df['sum_qtd_total'].sum()
    
    return df

def calcular_conversao_simulada(df, novos_shares):
    """Calcula nova conversão baseada nos novos shares"""
    df_sim = df.copy()
    df_sim['share_novo'] = df_sim['share_atual']
    
    # Aplicar novos shares
    for metodo, share in novos_shares.items():
        mask = df_sim['card_type'] == metodo
        if mask.any():
            df_sim.loc[mask, 'share_novo'] = share
    
    # Normalizar SEMPRE para garantir que soma 100%
    total_share = df_sim['share_novo'].sum()
    df_sim['share_normalizado'] = df_sim['share_novo'] / total_share
    
    # Calcular novas quantidades
    volume_total = df_sim['sum_qtd_total'].sum()
    df_sim['nova_qtd_total'] = df_sim['share_normalizado'] * volume_total
    df_sim['nova_qtd_autorizada'] = df_sim['nova_qtd_total'] * df_sim['conversao']
    
    # Nova conversão total
    nova_conversao = df_sim['nova_qtd_autorizada'].sum() / df_sim['nova_qtd_total'].sum()
    
    return nova_conversao, df_sim

def aplicar_cenario_completo(df, cenario_shares):
    """Aplica um cenário garantindo que todos os métodos sejam definidos"""
    shares_completos = {}
    
    for _, row in df.iterrows():
        metodo = row['card_type']
        if metodo in cenario_shares:
            shares_completos[metodo] = cenario_shares[metodo]
        else:
            shares_completos[metodo] = 0.001
    
    # Normalizar para somar exatamente 1.0
    total = sum(shares_completos.values())
    shares_completos = {k: v/total for k, v in shares_completos.items()}
    
    return shares_completos

def auto_ajustar_outros_metodos(df, metodo_alterado, novo_share_metodo):
    """Auto-ajusta os outros métodos proporcionalmente para manter 100%"""
    
    # Pegar shares atuais do session_state
    shares_atuais = {}
    for _, row in df.iterrows():
        metodo = row['card_type']
        shares_atuais[metodo] = st.session_state.get(f"share_{metodo}", row['share_atual'] * 100) / 100
    
    # Calcular quanto precisa ser ajustado
    share_original = shares_atuais[metodo_alterado]
    diferenca = (novo_share_metodo / 100) - share_original
    
    # Total dos outros métodos (excluindo o alterado)
    outros_metodos = {k: v for k, v in shares_atuais.items() if k != metodo_alterado}
    total_outros = sum(outros_metodos.values())
    
    if total_outros == 0:
        return False, "❌ Não é possível ajustar - outros métodos somam 0%"
    
    # Calcular o fator de ajuste para os outros métodos
    share_restante = 1.0 - (novo_share_metodo / 100)  # Quanto sobra para os outros
    fator_ajuste = share_restante / total_outros  # Fator para redistribuir
    
    # Aplicar ajustes proporcionais
    novos_shares = {}
    novos_shares[metodo_alterado] = novo_share_metodo
    
    for metodo, share_atual in outros_metodos.items():
        # Calcular novo share proporcional
        peso_relativo = share_atual / total_outros
        novo_share = share_restante * peso_relativo
        novos_shares[metodo] = novo_share * 100  # Converter para %
    
    # Atualizar session_state
    for metodo, novo_share in novos_shares.items():
        st.session_state[f"share_{metodo}"] = novo_share
    
    return True, f"✅ {metodo_alterado} ajustado para {novo_share_metodo:.1f}% e outros métodos redistribuídos proporcionalmente"

def main():
    # Título principal estilizado
    st.markdown("""
    <div class="main-header">
        <h1>🧮 Calculadora de Conversão por Share</h1>
        <p>Simule diferentes cenários e veja o impacto na conversão total em tempo real!</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Carregar dados
    df = load_data()
    conversao_atual = df['sum_autorizadas'].sum() / df['sum_qtd_total'].sum()
    
    # Sidebar estilizada
    st.sidebar.markdown('<div class="sidebar-header">🎛️ CENTRO DE CONTROLE</div>', unsafe_allow_html=True)
    
    # ==================== AUTO-AJUSTE PROPORCIONAL ====================
    st.sidebar.markdown('<div class="sidebar-header">⚖️ AUTO-AJUSTE INTELIGENTE</div>', unsafe_allow_html=True)
    
    # Selecionar método para alterar
    metodos_ordenados = df.sort_values('share_atual', ascending=False)['card_type'].tolist()
    
    metodo_para_alterar = st.sidebar.selectbox(
        "🎯 Método para alterar:",
        metodos_ordenados,
        help="Selecione o método que você quer definir um novo share"
    )
    
    # Mostrar share atual do método selecionado
    share_atual_metodo = st.session_state.get(f"share_{metodo_para_alterar}", 
                                              df[df['card_type'] == metodo_para_alterar]['share_atual'].iloc[0] * 100)
    
    # Card de informação estilizado
    st.sidebar.markdown(f"""
    <div class="metric-card-primary">
        📊 <strong>Share atual de {metodo_para_alterar}</strong><br>
        <span style="font-size: 1.5rem; font-weight: 700;">{share_atual_metodo:.1f}%</span>
    </div>
    """, unsafe_allow_html=True)
    
    # Slider para definir novo share
    novo_share_metodo = st.sidebar.slider(
        f"📈 Novo share para {metodo_para_alterar}:",
        min_value=0.0,
        max_value=80.0,
        value=share_atual_metodo,
        step=0.5,
        format="%.1f%%",
        help="Defina o novo share - outros métodos serão ajustados proporcionalmente",
        key="novo_share_slider"
    )
    
    # Mostrar preview da alteração
    diferenca_preview = novo_share_metodo - share_atual_metodo
    if abs(diferenca_preview) > 0.1:
        emoji = "📈" if diferenca_preview > 0 else "📉"
        
        if diferenca_preview > 0:
            st.sidebar.markdown(f"""
            <div class="metric-card-warning">
                {emoji} <strong>Alteração: +{diferenca_preview:.1f}%</strong><br>
                ⚠️ Outros métodos serão reduzidos proporcionalmente
            </div>
            """, unsafe_allow_html=True)
        else:
            st.sidebar.markdown(f"""
            <div class="metric-card-success">
                {emoji} <strong>Alteração: {diferenca_preview:.1f}%</strong><br>
                ✅ Outros métodos serão aumentados proporcionalmente
            </div>
            """, unsafe_allow_html=True)
    
    # Botão para aplicar auto-ajuste - com estilo especial
    st.sidebar.markdown('<div class="primary-button">', unsafe_allow_html=True)
    if st.sidebar.button("⚖️ Auto-Ajustar Outros Métodos", use_container_width=True):
        if abs(diferenca_preview) > 0.05:  # Só aplicar se mudança significativa
            sucesso, mensagem = auto_ajustar_outros_metodos(df, metodo_para_alterar, novo_share_metodo)
            if sucesso:
                st.sidebar.success(mensagem)
                st.rerun()
            else:
                st.sidebar.error(mensagem)
        else:
            st.sidebar.info("ℹ️ Alteração muito pequena - use o slider diretamente")
    st.sidebar.markdown('</div>', unsafe_allow_html=True)
    
    # Preview do ajuste estilizado
    if abs(diferenca_preview) > 0.1:
        # Calcular preview dos ajustes
        shares_atuais = {}
        for _, row in df.iterrows():
            metodo = row['card_type']
            shares_atuais[metodo] = st.session_state.get(f"share_{metodo}", row['share_atual'] * 100) / 100
        
        outros_metodos = {k: v for k, v in shares_atuais.items() if k != metodo_para_alterar}
        total_outros = sum(outros_metodos.values())
        share_restante = 1.0 - (novo_share_metodo / 100)
        
        if total_outros > 0:
            st.sidebar.markdown("""
            <div class="preview-box">
                <div class="preview-title">👀 Preview das Mudanças:</div>
            """, unsafe_allow_html=True)
            
            # Mostrar top 3 mudanças
            mudancas_preview = []
            for metodo, share_atual in outros_metodos.items():
                peso_relativo = share_atual / total_outros
                novo_share = share_restante * peso_relativo
                mudanca = (novo_share - share_atual) * 100
                mudancas_preview.append((metodo, mudanca))
            
            # Ordenar por magnitude da mudança
            mudancas_preview.sort(key=lambda x: abs(x[1]), reverse=True)
            
            for metodo, mudanca in mudancas_preview[:3]:
                emoji = "📉" if mudanca < 0 else "📈"
                st.sidebar.markdown(f"&nbsp;&nbsp;{emoji} <strong>{metodo}</strong>: {mudanca:+.1f}%")
            
            st.sidebar.markdown('</div>', unsafe_allow_html=True)
    
    st.sidebar.markdown("---")
    
    # Cenários predefinidos
    st.sidebar.markdown('<div class="sidebar-header">📋 CENÁRIOS RÁPIDOS</div>', unsafe_allow_html=True)
    scenarios = {
        "📊 Atual": dict(zip(df['card_type'], df['share_atual'])),
        "🚀 PIX Forte": {"PIX": 0.50, "CREDIT": 0.25, "DIGITAL_WALLET": 0.15, "BANK_PAY": 0.07, "DEBIT": 0.02, "MEAL_VOUCHER": 0.01},
        "💳 Cartão Forte": {"CREDIT": 0.45, "PIX": 0.30, "DIGITAL_WALLET": 0.15, "BANK_PAY": 0.07, "DEBIT": 0.02, "MEAL_VOUCHER": 0.01},
        "📱 Digital": {"DIGITAL_WALLET": 0.30, "PIX": 0.35, "CREDIT": 0.25, "BANK_PAY": 0.07, "DEBIT": 0.02, "MEAL_VOUCHER": 0.01},
        "💎 Alta Conversão": {"CASH": 0.15, "OTHER_VOUCHER": 0.10, "FOOD_VOUCHER": 0.05, "PIX": 0.35, "CREDIT": 0.30, "DIGITAL_WALLET": 0.05}
    }
    
    scenario_selected = st.sidebar.selectbox("Escolha um cenário:", list(scenarios.keys()))
    
    if st.sidebar.button("🔄 Aplicar Cenário", use_container_width=True):
        if scenario_selected == "📊 Atual":
            for metodo, share in scenarios[scenario_selected].items():
                st.session_state[f"share_{metodo}"] = share * 100
        else:
            shares_normalizados = aplicar_cenario_completo(df, scenarios[scenario_selected])
            for metodo, share in shares_normalizados.items():
                st.session_state[f"share_{metodo}"] = share * 100
        st.rerun()
    
    st.sidebar.markdown("---")

    # Controles manuais
    st.sidebar.markdown('<div class="sidebar-header">🎚️ AJUSTES MANUAIS</div>', unsafe_allow_html=True)
    st.sidebar.info("💡 Use o Auto-Ajuste acima para manter 100% automaticamente!")
    
    novos_shares = {}
    
    # Ordenar métodos por share atual (maiores primeiro)
    df_sorted = df.sort_values('share_atual', ascending=False)
    
    for _, row in df_sorted.iterrows():
        metodo = row['card_type']
        share_atual = row['share_atual']
        
        # Determinar range apropriado baseado no share atual
        if share_atual > 0.1:  # Métodos grandes (>10%)
            max_value = 80.0
            step = 1.0
        elif share_atual > 0.01:  # Métodos médios (1-10%)
            max_value = 30.0
            step = 0.5
        else:  # Métodos pequenos (<1%)
            max_value = 10.0
            step = 0.1
        
        # Exibir share atual como referência
        help_text = f"Atual: {share_atual:.2%} | Conversão: {row['conversao']:.2%}"
        
        valor = st.sidebar.slider(
            metodo,
            min_value=0.0,
            max_value=max_value,
            value=st.session_state.get(f"share_{metodo}", share_atual * 100),
            step=step,
            format="%.1f%%",
            help=help_text,
            key=f"share_{metodo}"
        )
        novos_shares[metodo] = valor / 100
    
    # Verificação e alerta sobre normalização
    total = sum(novos_shares.values())
    if abs(total - 1.0) > 0.001:
        if total > 1.02:
            st.sidebar.warning(f"⚠️ Total: {total:.1%} - Use o Auto-Ajuste!")
        elif total < 0.98:
            st.sidebar.warning(f"⚠️ Total: {total:.1%} - Use o Auto-Ajuste!")
        else:
            st.sidebar.info(f"ℹ️ Total: {total:.1%} - Será normalizado automaticamente")
    else:
        st.sidebar.success(f"✅ Total: {total:.1%} - Perfeito!")
    
    # Área principal
    nova_conversao, df_simulado = calcular_conversao_simulada(df, novos_shares)
    diferenca = nova_conversao - conversao_atual
    
    # Verificação adicional: garantir que shares normalizados somem 100%
    total_normalizado = df_simulado['share_normalizado'].sum()
    
    # Métricas principais
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("🎯 Conversão Atual", f"{conversao_atual:.4%}")
    with col2:
        st.metric("🔮 Conversão Simulada", f"{nova_conversao:.4%}", f"{diferenca:+.4%}")
    with col3:
        st.metric("📈 Impacto (p.b.)", f"{diferenca*10000:+.1f}")
    
    # Status da normalização
    if abs(total_normalizado - 1.0) < 0.0001:
        st.success(f"✅ Shares normalizados: {total_normalizado:.4%} - Cálculo perfeito!")
    else:
        st.warning(f"⚠️ Shares normalizados: {total_normalizado:.4%} - Use o Auto-Ajuste para precisão!")
    
    # Tabs
    tab1, tab2, tab3 = st.tabs(["📊 Gráficos Interativos", "📋 Tabela Detalhada", "🔍 Análise Avançada"])
    
    with tab1:
        col_g1, col_g2 = st.columns(2)
        
        with col_g1:
            st.subheader("📊 Comparação de Shares")
            
            # Gráfico com cores CORRIGIDAS
            principais = df_simulado.nlargest(7, 'share_atual')
            
            fig = go.Figure()
            fig.add_trace(go.Bar(
                name='Atual',
                x=principais['card_type'],
                y=principais['share_atual'] * 100,
                marker_color='#91f5cd',  # CORRIGIDO - removido 'ff'
                text=principais['share_atual'].apply(lambda x: f"{x:.1%}"),
                textposition='auto',
                opacity=0.8
            ))
            fig.add_trace(go.Bar(
                name='Simulado', 
                x=principais['card_type'],
                y=principais['share_normalizado'] * 100,
                marker_color='#6a032e',
                text=principais['share_normalizado'].apply(lambda x: f"{x:.1%}"),
                textposition='auto'
            ))
            
            fig.update_layout(
                barmode='group', 
                yaxis_title="Share (%)",
                height=400,
                showlegend=True,
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(family="Inter", size=12, color="#6a032e")
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col_g2:
            st.subheader("🎯 Conversão vs Share")
            
            # Scatter plot com cores CORRIGIDAS
            fig2 = px.scatter(
                df_simulado,
                x='share_normalizado',
                y='conversao',
                size='nova_qtd_total',
                hover_name='card_type',
                color='conversao',
                color_continuous_scale=['#6a032e', '#91f5cd', '#7de3b8'],  # CORRIGIDO
                labels={'share_normalizado': 'Share Simulado (%)', 'conversao': 'Conversão (%)'},
                title="Oportunidades (tamanho = volume)"
            )
            
            fig2.add_hline(y=conversao_atual, line_dash="dash", line_color="#6a032e", 
                          annotation_text=f"Conversão Atual: {conversao_atual:.2%}")
            
            fig2.update_layout(
                height=400,
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(family="Inter", size=12, color="#6a032e")
            )
            st.plotly_chart(fig2, use_container_width=True)
        
        # Principais alterações
        st.subheader("🔍 Principais Alterações")
        df_mudancas = df_simulado.copy()
        df_mudancas['mudanca'] = df_mudancas['share_normalizado'] - df_mudancas['share_atual']
        mudancas_significativas = df_mudancas[abs(df_mudancas['mudanca']) > 0.005].sort_values('mudanca', key=abs, ascending=False)
        
        if len(mudancas_significativas) > 0:
            cols_mudanca = st.columns(min(4, len(mudancas_significativas)))
            for i, (_, row) in enumerate(mudancas_significativas.head(4).iterrows()):
                with cols_mudanca[i]:
                    emoji = "📈" if row['mudanca'] > 0 else "📉"
                    st.metric(
                        f"{emoji} {row['card_type']}",
                        f"{row['share_normalizado']:.1%}",
                        f"{row['mudanca']:+.1%}"
                    )
        else:
            st.info("ℹ️ Nenhuma alteração significativa nos shares (>0.5%)")
    
    with tab2:
        st.subheader("📋 Tabela Completa da Simulação")
        
        df_display = df_simulado[['card_type', 'conversao', 'share_atual', 'share_normalizado']].copy()
        df_display['mudanca_share'] = df_display['share_normalizado'] - df_display['share_atual']
        df_display['nova_qtd_total'] = df_simulado['nova_qtd_total']
        df_display['nova_qtd_autorizada'] = df_simulado['nova_qtd_autorizada']
        
        df_display = df_display.sort_values('share_normalizado', ascending=False)
        
        st.dataframe(
            df_display,
            column_config={
                "card_type": st.column_config.TextColumn("🎯 Método"),
                "conversao": st.column_config.NumberColumn("📈 Conversão", format="%.2%%"),
                "share_atual": st.column_config.NumberColumn("📊 Share Atual", format="%.2%%"),
                "share_normalizado": st.column_config.NumberColumn("🎯 Share Simulado", format="%.2%%"),
                "mudanca_share": st.column_config.NumberColumn("📈 Mudança", format="+%.2%%"),
                "nova_qtd_total": st.column_config.NumberColumn("📊 Nova Qtd Total", format="%,.0f"),
                "nova_qtd_autorizada": st.column_config.NumberColumn("✅ Nova Qtd Autorizada", format="%,.0f")
            },
            hide_index=True,
            use_container_width=True
        )
        
        # Resumo dos totais
        st.markdown("---")
        col_t1, col_t2, col_t3, col_t4 = st.columns(4)
        with col_t1:
            st.metric("📊 Total Volume", f"{df_simulado['nova_qtd_total'].sum():,.0f}")
        with col_t2:
            st.metric("✅ Total Autorizado", f"{df_simulado['nova_qtd_autorizada'].sum():,.0f}")
        with col_t3:
            st.metric("🎯 Share Check", f"{df_simulado['share_normalizado'].sum():.4%}")
        with col_t4:
            impacto_volume = df_simulado['nova_qtd_autorizada'].sum() - df['sum_autorizadas'].sum()
            st.metric("📈 Δ Autorizações", f"{impacto_volume:+,.0f}")
    
    with tab3:
        st.subheader("🔬 Análise Avançada")
        
        col_a1, col_a2 = st.columns(2)
        
        with col_a1:
            st.markdown("""
            <div class="analysis-card">
                <h4>🏆 Ranking por Conversão</h4>
            </div>
            """, unsafe_allow_html=True)
            
            ranking = df.sort_values('conversao', ascending=False)
            
            for i, (_, row) in enumerate(ranking.head(5).iterrows()):
                emoji = ["🥇", "🥈", "🥉", "4️⃣", "5️⃣"][i]
                st.write(f"{emoji} **{row['card_type']}**: {row['conversao']:.2%} (Share atual: {row['share_atual']:.1%})")
            
            st.markdown("""
            <div class="analysis-card">
                <h4>💡 Dica Inteligente</h4>
            </div>
            """, unsafe_allow_html=True)
            melhor_metodo = ranking.iloc[0]['card_type']
            st.info(f"🎯 Use o Auto-Ajuste para aumentar **{melhor_metodo}** (melhor conversão) e redistribuir automaticamente!")
        
        with col_a2:
            st.markdown("""
            <div class="analysis-card">
                <h4>🚀 Simulador Rápido</h4>
            </div>
            """, unsafe_allow_html=True)
            
            # Botões para testes rápidos
            if st.button("🚀 PIX +5%", use_container_width=True):
                if auto_ajustar_outros_metodos(df, "PIX", st.session_state.get("share_PIX", 34.3) + 5.0)[0]:
                    st.rerun()
            
            if st.button("💳 CREDIT +5%", use_container_width=True):
                if auto_ajustar_outros_metodos(df, "CREDIT", st.session_state.get("share_CREDIT", 32.6) + 5.0)[0]:
                    st.rerun()
            
            if st.button("📱 DIGITAL_WALLET +3%", use_container_width=True):
                if auto_ajustar_outros_metodos(df, "DIGITAL_WALLET", st.session_state.get("share_DIGITAL_WALLET", 12.5) + 3.0)[0]:
                    st.rerun()
            
            st.markdown("""
            <div class="analysis-card">
                <h4>⚖️ Equilíbrio Automático</h4>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button("⚖️ Equilibrar TOP 3", use_container_width=True):
                # Pegar os 3 maiores e equilibrar entre eles
                top3 = df.nlargest(3, 'share_atual')['card_type'].tolist()
                share_cada = 90 / 3  # 90% dividido entre 3 = 30% cada
                
                for metodo in top3:
                    st.session_state[f"share_{metodo}"] = share_cada
                
                # Outros métodos dividem os 10% restantes
                outros = df[~df['card_type'].isin(top3)]
                share_outros = 10 / len(outros)
                
                for _, row in outros.iterrows():
                    st.session_state[f"share_{row['card_type']}"] = share_outros
                
                st.rerun()
        
        # Cenários extremos
        st.markdown("""
        <div class="analysis-card">
            <h4>🧪 Cenários Extremos</h4>
        </div>
        """, unsafe_allow_html=True)
        
        col_e1, col_e2, col_e3 = st.columns(3)
        
        with col_e1:
            top3_metodos = df.nlargest(3, 'conversao')['card_type'].tolist()
            cenario_top3 = {m: 1/3 for m in top3_metodos}
            shares_top3 = aplicar_cenario_completo(df, cenario_top3)
            conv_top3, _ = calcular_conversao_simulada(df, shares_top3)
            
            st.metric(
                "🏆 Top 3 Conversões",
                f"{conv_top3:.3%}",
                delta=f"{conv_top3-conversao_atual:+.3%}",
                help=f"Focar em: {', '.join(top3_metodos)}"
            )
        
        with col_e2:
            top2_metodos = df.nlargest(2, 'share_atual')['card_type'].tolist()
            cenario_top2 = {top2_metodos[0]: 0.5, top2_metodos[1]: 0.5}
            shares_top2 = aplicar_cenario_completo(df, cenario_top2)
            conv_top2, _ = calcular_conversao_simulada(df, shares_top2)
            
            st.metric(
                "⚖️ 50/50 Principais",
                f"{conv_top2:.3%}",
                delta=f"{conv_top2-conversao_atual:+.3%}",
                help=f"{top2_metodos[0]} + {top2_metodos[1]}"
            )
        
        with col_e3:
            cenario_otimo = {"PIX": 0.4, "CREDIT": 0.3, "CASH": 0.1, "OTHER_VOUCHER": 0.1, "DIGITAL_WALLET": 0.1}
            shares_otimo = aplicar_cenario_completo(df, cenario_otimo)
            conv_otimo, _ = calcular_conversao_simulada(df, shares_otimo)
            
            st.metric(
                "🎯 Mix Otimizado",
                f"{conv_otimo:.3%}",
                delta=f"{conv_otimo-conversao_atual:+.3%}",
                help="Balance entre conversão e volume"
            )

if __name__ == "__main__":
    main()
