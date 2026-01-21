# -*- coding: utf-8 -*-
"""
INFORME DE ANÁLISIS DE VENTAS
Departamento de Análisis de Ventas
Script para análisis y visualización de datos de ventas
"""

# ============================================================================
# IMPORTAR LIBRERÍAS NECESARIAS
# ============================================================================
import pandas as pd
import matplotlib.pyplot as plt
import os

# CONFIGURACIÓN INICIAL - CREAR CARPETA SALIDA SI NO EXISTE
if not os.path.exists('salida'):
    os.makedirs('salida')
    print("✅ Carpeta 'salida' creada")

# Configurar el estilo de los gráficos
plt.style.use('default')
plt.rcParams['figure.figsize'] = (10, 6)
plt.rcParams['font.size'] = 10

# ============================================================================
# TAREA 1 — Carga y análisis de datos (Pandas)
# ============================================================================
print("=" * 60)
print("TAREA 1 - CARGA Y ANÁLISIS DE DATOS")
print("=" * 60)

# Cargar el archivo CSV
df = pd.read_csv('datos_ventas.csv')

print("\n1. PRIMERAS FILAS DEL DATASET:")
print(df.head())

print("\n2. INFORMACIÓN DEL DATASET:")
print(df.info())

print("\n3. COLUMNAS DISPONIBLES:")
print(df.columns.tolist())

print("\n4. EXPLICACIÓN DE LAS COLUMNAS:")
print("""
• Nombre: Nombre del comercial (Ana, Luis, Marta, Carlos)
• Mes: Mes del año en que se realizó la venta (Enero a Junio)
• Unidades: Cantidad de unidades vendidas por el comercial en ese mes
• Importe: Valor total de la venta en euros (€)
""")

# ============================================================================
# TAREA 2 — Tabla resumen de datos
# ============================================================================
print("\n" + "=" * 60)
print("TAREA 2 - TABLA RESUMEN DE DATOS")
print("=" * 60)

# Crear tabla HTML con formato mejorado
tabla_html = df.to_html(
    index=False,
    classes='table table-striped',
    border=1,
    justify='center'
)

# Guardar tabla HTML
with open('salida/tabla_datos.html', 'w', encoding='utf-8') as f:
    f.write("""
<!DOCTYPE html>
<html>
<head>
    <title>Tabla de Datos de Ventas</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; }
        h1 { color: #2c3e50; }
        table { border-collapse: collapse; width: 100%; }
        th { background-color: #3498db; color: white; padding: 10px; }
        td { padding: 8px; text-align: center; border: 1px solid #ddd; }
        tr:nth-child(even) { background-color: #f2f2f2; }
    </style>
</head>
<body>
    <h1>📊 Datos Completos de Ventas</h1>
    <p>Total de registros: """ + str(len(df)) + """</p>
    """ + tabla_html + """
</body>
</html>
""")

print("✅ Tabla HTML guardada en: salida/tabla_datos.html")

# ============================================================================
# TAREA 3 — Cálculo de valores agregados
# ============================================================================
print("\n" + "=" * 60)
print("TAREA 3 - CÁLCULO DE VALORES AGREGADOS")
print("=" * 60)

# 1. Total de unidades vendidas
total_unidades = df['Unidades'].sum()
print(f"\n1. Total de unidades vendidas: {total_unidades:,} unidades")

# 2. Total de importe
total_importe = df['Importe'].sum()
print(f"2. Total de importe: €{total_importe:,}")

# 3. Media de unidades por venta
media_unidades = df['Unidades'].mean()
print(f"3. Media de unidades por venta: {media_unidades:.2f} unidades")

# 4. Comercial con mayor importe total
importe_por_comercial = df.groupby('Nombre')['Importe'].sum()
comercial_max_importe = importe_por_comercial.idxmax()
max_importe = importe_por_comercial.max()

print(f"4. Comercial con mayor importe total: {comercial_max_importe} (€{max_importe:,})")

# Mostrar ranking completo de comerciales
print("\n📈 RANKING DE COMERCIALES POR IMPORTE TOTAL:")
ranking = df.groupby('Nombre')['Importe'].sum().sort_values(ascending=False)
for i, (comercial, importe) in enumerate(ranking.items(), 1):
    print(f"   {i}. {comercial}: €{importe:,}")

# ============================================================================
# TAREA 4 — Gráficos obligatorios (Matplotlib)
# ============================================================================
print("\n" + "=" * 60)
print("TAREA 4 - CREACIÓN DE GRÁFICOS")
print("=" * 60)

# ----------------------------------------------------------------------------
# GRÁFICO 1 — Líneas: Evolución de unidades vendidas por mes
# ----------------------------------------------------------------------------
print("\n📈 Creando Gráfico 1: Evolución por mes...")

# Ordenar meses correctamente
orden_meses = ['Enero', 'Febrero', 'Marzo', 'Abril', 'Mayo', 'Junio']
df['Mes'] = pd.Categorical(df['Mes'], categories=orden_meses, ordered=True)

# Agrupar por mes
unidades_por_mes = df.groupby('Mes')['Unidades'].sum()

# Crear gráfico de líneas
plt.figure(figsize=(12, 6))
plt.plot(unidades_por_mes.index, unidades_por_mes.values, 
         marker='o', linewidth=2, markersize=8, color='#3498db')

plt.title('Evolución de Unidades Vendidas por Mes', fontsize=14, fontweight='bold')
plt.xlabel('Mes', fontsize=12)
plt.ylabel('Unidades Vendidas', fontsize=12)
plt.grid(True, alpha=0.3)
plt.xticks(rotation=45)

# Añadir etiquetas con los valores
for mes, valor in zip(unidades_por_mes.index, unidades_por_mes.values):
    plt.text(mes, valor, f'{valor:,}', ha='center', va='bottom', fontweight='bold')

plt.tight_layout()
plt.savefig('salida/grafico_lineas_unidades.png', dpi=300, bbox_inches='tight')
plt.close()
print("✅ Gráfico 1 guardado: salida/grafico_lineas_unidades.png")

# ----------------------------------------------------------------------------
# GRÁFICO 2 — Barras: Importe total por comercial
# ----------------------------------------------------------------------------
print("\n📊 Creando Gráfico 2: Importe por comercial...")

# Calcular importe total por comercial
importe_comercial = df.groupby('Nombre')['Importe'].sum().sort_values()

# Crear gráfico de barras
plt.figure(figsize=(10, 6))
bars = plt.barh(importe_comercial.index, importe_comercial.values, 
                color=['#2ecc71', '#3498db', '#9b59b6', '#e74c3c'])

plt.title('Importe Total por Comercial', fontsize=14, fontweight='bold')
plt.xlabel('Importe Total (€)', fontsize=12)
plt.ylabel('Comercial', fontsize=12)
plt.grid(True, alpha=0.3, axis='x')

# Añadir etiquetas con los valores
for bar in bars:
    width = bar.get_width()
    plt.text(width + 100, bar.get_y() + bar.get_height()/2, 
             f'€{width:,}', va='center', fontweight='bold')

plt.tight_layout()
plt.savefig('salida/grafico_barras_importe.png', dpi=300, bbox_inches='tight')
plt.close()
print("✅ Gráfico 2 guardado: salida/grafico_barras_importe.png")

# ----------------------------------------------------------------------------
# GRÁFICO 3 — Sector: Reparto de unidades por comercial
# ----------------------------------------------------------------------------
print("\n🥧 Creando Gráfico 3: Reparto de unidades...")

# Calcular unidades totales por comercial
unidades_comercial = df.groupby('Nombre')['Unidades'].sum()

# Crear gráfico de sectores (pie chart)
plt.figure(figsize=(8, 8))
colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4']
explode = (0.05, 0.05, 0.05, 0.05)  # Separar ligeramente las porciones

wedges, texts, autotexts = plt.pie(
    unidades_comercial.values,
    labels=unidades_comercial.index,
    autopct='%1.1f%%',
    startangle=90,
    colors=colors,
    explode=explode,
    shadow=True
)

plt.title('Reparto de Unidades por Comercial', fontsize=14, fontweight='bold')

# Mejorar la presentación de porcentajes
for autotext in autotexts:
    autotext.set_color('white')
    autotext.set_fontweight('bold')
    autotext.set_fontsize(10)

plt.tight_layout()
plt.savefig('salida/grafico_sector_unidades.png', dpi=300, bbox_inches='tight')
plt.close()
print("✅ Gráfico 3 guardado: salida/grafico_sector_unidades.png")

# ============================================================================
# TAREA 5 — Informe final en HTML
# ============================================================================
print("\n" + "=" * 60)
print("TAREA 5 - CREANDO INFORME FINAL HTML")
print("=" * 60)

# Calcular métricas adicionales para el informe
total_ventas = len(df)
mejor_mes = unidades_por_mes.idxmax()
unidades_mejor_mes = unidades_por_mes.max()
porcentaje_marta = (unidades_comercial['Marta'] / unidades_comercial.sum()) * 100

# Crear el informe HTML
html_content = f"""
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>📈 Informe de Análisis de Ventas</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #333;
            background-color: #f5f7fa;
            padding: 20px;
            max-width: 1200px;
            margin: 0 auto;
        }}
        
        header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 40px;
            border-radius: 10px;
            margin-bottom: 30px;
            text-align: center;
        }}
        
        h1 {{
            font-size: 2.5em;
            margin-bottom: 10px;
        }}
        
        .subtitle {{
            font-size: 1.2em;
            opacity: 0.9;
        }}
        
        .container {{
            display: grid;
            grid-template-columns: 1fr;
            gap: 30px;
        }}
        
        .section {{
            background: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }}
        
        .section-title {{
            color: #2c3e50;
            border-bottom: 3px solid #3498db;
            padding-bottom: 10px;
            margin-bottom: 20px;
            display: flex;
            align-items: center;
            gap: 10px;
        }}
        
        .section-title i {{
            font-size: 1.5em;
        }}
        
        .metrics-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin: 20px 0;
        }}
        
        .metric-card {{
            background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
            color: white;
            padding: 20px;
            border-radius: 8px;
            text-align: center;
        }}
        
        .metric-value {{
            font-size: 2em;
            font-weight: bold;
            margin: 10px 0;
        }}
        
        .metric-label {{
            font-size: 0.9em;
            opacity: 0.9;
        }}
        
        .graphics-container {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
            margin-top: 20px;
        }}
        
        .graphic-item {{
            text-align: center;
        }}
        
        .graphic-item img {{
            width: 100%;
            max-width: 400px;
            height: auto;
            border-radius: 8px;
            box-shadow: 0 3px 10px rgba(0,0,0,0.1);
        }}
        
        .graphic-caption {{
            margin-top: 10px;
            font-style: italic;
            color: #666;
        }}
        
        .conclusion {{
            background: #e8f4fc;
            padding: 20px;
            border-radius: 8px;
            margin-top: 20px;
            border-left: 5px solid #3498db;
        }}
        
        footer {{
            text-align: center;
            margin-top: 40px;
            padding: 20px;
            color: #666;
            border-top: 1px solid #ddd;
        }}
        
        @media (max-width: 768px) {{
            .metrics-grid {{
                grid-template-columns: 1fr;
            }}
            
            .graphics-container {{
                grid-template-columns: 1fr;
            }}
        }}
    </style>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
</head>
<body>
    <header>
        <h1><i class="fas fa-chart-line"></i> INFORME DE ANÁLISIS DE VENTAS</h1>
        <p class="subtitle">Departamento de Análisis de Ventas - Período: Enero a Junio</p>
        <p>Generado automáticamente el {pd.Timestamp.now().strftime('%d/%m/%Y %H:%M')}</p>
    </header>
    
    <div class="container">
        <section class="section">
            <h2 class="section-title"><i class="fas fa-info-circle"></i> Resumen Ejecutivo</h2>
            <p>Este informe analiza el desempeño de ventas del primer semestre del año. 
            Incluye evolución mensual, comparativa entre comerciales y distribución del 
            volumen total de ventas.</p>
            
            <div class="metrics-grid">
                <div class="metric-card">
                    <div class="metric-label">TOTAL UNIDADES</div>
                    <div class="metric-value">{total_unidades:,}</div>
                    <div class="metric-label">unidades vendidas</div>
                </div>
                
                <div class="metric-card">
                    <div class="metric-label">TOTAL IMPORTE</div>
                    <div class="metric-value">€{total_importe:,}</div>
                    <div class="metric-label">en ventas</div>
                </div>
                
                <div class="metric-card">
                    <div class="metric-label">MEJOR COMERCIAL</div>
                    <div class="metric-value">{comercial_max_importe}</div>
                    <div class="metric-label">€{max_importe:,}</div>
                </div>
                
                <div class="metric-card">
                    <div class="metric-label">MEJOR MES</div>
                    <div class="metric-value">{mejor_mes}</div>
                    <div class="metric-label">{unidades_mejor_mes:,} unidades</div>
                </div>
            </div>
        </section>
        
        <section class="section">
            <h2 class="section-title"><i class="fas fa-chart-line"></i> Evolución de Ventas por Mes</h2>
            <p>Análisis de la tendencia de unidades vendidas durante el primer semestre.</p>
            
            <div class="graphics-container">
                <div class="graphic-item">
                    <img src="grafico_lineas_unidades.png" alt="Evolución por mes">
                    <p class="graphic-caption">Gráfico 1: Evolución mensual de unidades vendidas</p>
                </div>
            </div>
            
            <div class="conclusion">
                <h3><i class="fas fa-lightbulb"></i> Observación:</h3>
                <p>Las ventas muestran una tendencia <strong>ascendente constante</strong> durante todo el semestre. 
                El mes de <strong>Junio</strong> registró el mayor volumen de ventas con {unidades_mejor_mes:,} unidades.</p>
            </div>
        </section>
        
        <section class="section">
            <h2 class="section-title"><i class="fas fa-user-tie"></i> Desempeño por Comercial</h2>
            <p>Comparativa del rendimiento individual de cada miembro del equipo comercial.</p>
            
            <div class="graphics-container">
                <div class="graphic-item">
                    <img src="grafico_barras_importe.png" alt="Importe por comercial">
                    <p class="graphic-caption">Gráfico 2: Importe total generado por cada comercial</p>
                </div>
                
                <div class="graphic-item">
                    <img src="grafico_sector_unidades.png" alt="Reparto de unidades">
                    <p class="graphic-caption">Gráfico 3: Distribución porcentual de unidades vendidas</p>
                </div>
            </div>
            
            <div class="conclusion">
                <h3><i class="fas fa-trophy"></i> Resultados Destacados:</h3>
                <ul style="margin-left: 20px; margin-top: 10px;">
                    <li><strong>{comercial_max_importe}</strong> es el comercial con mayor facturación (€{max_importe:,})</li>
                    <li><strong>Marta</strong> lidera en unidades vendidas con {unidades_comercial['Marta']:,} unidades ({porcentaje_marta:.1f}% del total)</li>
                    <li>El equipo muestra una distribución equilibrada con contribuciones significativas de todos los miembros</li>
                </ul>
            </div>
        </section>
        
        <section class="section">
            <h2 class="section-title"><i class="fas fa-chart-pie"></i> Datos Detallados</h2>
            <p>Tabla completa con todos los registros de ventas analizados.</p>
            <div style="overflow-x: auto;">
                {df.to_html(index=False, classes='table', border=1)}
            </div>
        </section>
    </div>
    
    <footer>
        <p><i class="fas fa-file-alt"></i> <strong>Informe generado automáticamente</strong></p>
        <p>Departamento de Análisis de Ventas | Sistema de Reportes Visuales</p>
        <p>© {pd.Timestamp.now().year} - Todos los derechos reservados</p>
    </footer>
</body>
</html>
"""

# Guardar el informe HTML
with open('salida/informe_final.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("✅ Informe HTML guardado en: salida/informe_final.html")

# ============================================================================
# RESUMEN FINAL
# ============================================================================
print("\n" + "=" * 60)
print("🎉 PROCESO COMPLETADO CON ÉXITO")
print("=" * 60)

print(f"""
📁 ARCHIVOS GENERADOS:
1. salida/tabla_datos.html        - Tabla completa de datos
2. salida/grafico_lineas_unidades.png - Gráfico de evolución mensual
3. salida/grafico_barras_importe.png  - Gráfico de barras por comercial
4. salida/grafico_sector_unidades.png - Gráfico de reparto
5. salida/informe_final.html      - Informe completo HTML

📊 RESULTADOS CLAVE:
• Total unidades vendidas: {total_unidades:,}
• Total importe generado: €{total_importe:,}
• Mejor comercial: {comercial_max_importe} (€{max_importe:,})
• Media por venta: {media_unidades:.1f} unidades

📋 PARA VISUALIZAR EL INFORME:
1. Abre el archivo 'salida/informe_final.html' en tu navegador
2. Haz doble clic o arrastra el archivo a Chrome/Safari/Firefox

🔄 PARA VOLVER A EJECUTAR:
python3 analisis_ventas.py
""")
print("=" * 60)