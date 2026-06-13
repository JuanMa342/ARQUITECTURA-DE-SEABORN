import seaborn as sns
import matplotlib.pyplot as plt

# Traemos el Data Set 'tips' de Seaborn
tips = sns.load_dataset('tips')

# Imprimo el Data Frame para visualizar las columnas disponibles
print(tips)

# Grafico las propinas por día de la Semana

# Configuracion de estilo y tamaño de la figura
sns.set(style='whitegrid') # Estilo de fondo del gráfico
plt.figure(figsize=(10,6)) # Tamaño de la figura en pulgadas (ancho , alto)

# Crear un gráfico de barras de promedio de propinas por día
sns.barplot(x='day',y='tip',data=tips,palette='Set2') # 'day' y 'tip' son columnas en 'tips'

# Añadir título y etiquetas de los ejes
plt.title('Promedio de Propinas por Día de la Semana')
plt.xlabel('Día de la Semana')
plt.ylabel('Promedio de Propina')

# Mostrar el gráfico
plt.show()

print('''
El gráfico de los datos en el Data Frame son mucho mas agradables visualmente 
con la librería "Seaborn" que con la librería "Matplotlib".
Y un análisis que podemos hacer en base al gráfico de los datos en el Data Set con la 
librería "Seaborn" es que en los fines de semana se generan mas propinas que en los días 
de semana.
Luego a los datos dentro de los Data Sets los volcamos a un gráfico ó los graficamos en 
un gráfico que sea amigable y visualmente mas atractivo y sobre ese gráfico amigable, 
luego vemos patrones en los datos del Data Set y con esos patrones luego tomamos 
decisiones informadas ó estratégicas.
''')

# Vamos a ver todos los Data Sets disponibles en la librería Seaborn para usar y poder luego graficarlos a los datos dentro del Data Set
print(f'''
{sns.get_dataset_names()}
''')

# Seleccionamos un Data Set propio de la librería "Seaborn" y lo visualizamos en la interfaz
dowjones = sns.load_dataset('dowjones')
print(dowjones)