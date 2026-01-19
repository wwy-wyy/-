import plotly.graph_objects as go  # Импортируем Plotly для графика

# Данные для осей
x = df['Rooms']            # Количество комнат
y = df['BuildingArea']     # Площадь здания
z = df['Price']            # Цена

# Создаем 3D график точек
fig = go.Figure(data=[go.Scatter3d(
    x=x,  # Ось X — комнаты
    y=y,  # Ось Y — площадь
    z=z,  # Ось Z — цена
    mode='markers',  # Показываем точки
    marker=dict(
        size=5,  # Размер точек
        color=z,  # Раскраска по цене
        colorscale='Viridis',  # Цветовая схема
        opacity=0.8,  # Прозрачность
        colorbar=dict(title='Price')  # Надпись у цветовой шкалы
    )
)])

# Настройка сцены и размеров
fig.update_layout(
    scene=dict(
        xaxis_title='Rooms',  # Название оси X
        yaxis_title='Building Area',  # Название Y
        zaxis_title='Price',  # Название Z
        yaxis=dict(range=[0, 2000])  # Ограничение по площади
    ),
    width=800,  # Ширина графика
    height=600  # Высота графика
)

fig.show()  # Показываем график

import pandas as pd
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from scipy.interpolate import griddata

# Загружаем данные
df = pd.read_csv('melb_data.csv')

# 1. Барчарт: количество объявлений по регионам
region_counts = df['Regionname'].value_counts().reset_index()
region_counts.columns = ['Regionname', 'Count']
map_trace = go.Bar(
    x=region_counts['Regionname'],
    y=region_counts['Count'],
    marker=dict(color='lightblue'),
    name='Объявления'
)

# 2. Барчарт: средняя цена по регионам
region_avg_price = df.groupby('Regionname')['Price'].mean().reset_index()
bar_trace = go.Bar(
    x=region_avg_price['Regionname'],
    y=region_avg_price['Price'],
    marker=dict(color='crimson'),
    name='Средняя цена'
)

# 3. Создаем 3D поверхность для интерполяции
df3d = df[['YearBuilt', 'Regionname', 'Price']].dropna()
region_codes, _ = pd.factorize(df3d['Regionname'])

X = df3d['YearBuilt'].values
Y = region_codes
Z = df3d['Price'].values
Z = np.maximum(Z, 0)  # убираем отрицательные значения

# Создаем сетку для интерполяции
xi = np.linspace(X.min(), X.max(), 30)
yi = np.linspace(Y.min(), Y.max(), 30)
Xi, Yi = np.meshgrid(xi, yi)

# Интерполируем данные
Zi = griddata((X, Y), Z, (Xi, Yi), method='cubic', fill_value=np.nan)

# Заменяем NaN на 0 и убираем отрицательные значения
Zi = np.nan_to_num(Zi, nan=0)
Zi = np.maximum(Zi, 0)

# Создаем график поверхности
surface_trace = go.Surface(z=Zi, x=Xi, y=Yi, colorscale='Viridis', showscale=False)

# Создаем сетку для графиков
fig = make_subplots(
    rows=2,
    cols=2,
    column_widths=[0.6, 0.4],
    row_heights=[0.4, 0.6],
    specs=[
        [{"type": "bar"}, {"type": "bar"}],
        [{"type": "surface"}, None]
    ],
    subplot_titles=(
        'Количество объявлений',
        'Средняя цена',
        'Интерполяционная поверхность'
    )
)

# Добавляем графики
fig.add_trace(map_trace, row=1, col=1)
fig.add_trace(bar_trace, row=1, col=2)
fig.add_trace(surface_trace, row=2, col=1)

# Настраиваем вид
fig.update_layout(
    height=700,
    width=1000,
    title_text='Аналитика по недвижимости Melbourne',
    template='plotly_dark'
)

# Показываем
fig.show()

# Проверьте диапазон после интерполяции
print("Диапазон Zi после интерполяции:", np.min(Zi), np.max(Zi))

import plotly.graph_objects as go

# Создаем пустую фигуру для отображения карты
fig = go.Figure()

# Добавляем на карту метки (точки) с помощью Scattergeo
fig.add_trace(go.Scattergeo(
    lat=df['Lattitude'],      # Массив широт для каждой точки
    lon=df['Longtitude'],     # Массив долгот для каждой точки
    text=df['Address'],       # Подсказки (тексты) при наведении — адреса
    mode='markers',           # Режим отображения — только точки-маркеры
    marker=dict(
        size=8,               # Размер маркера
        color='blue',         # Цвет маркеров — синий
        opacity=0.8           # Прозрачность маркеров (от 0 до 1)
    )
))

# Обновляем макет карты для настройки внешнего вида и параметров
fig.update_layout(
    title='Карта по адресам',  # Заголовок карты
    geo=dict(
        scope='world',                        # Отображение — весь мир
        projection_type='mercator',           # Тип проекции — меркатор
        showland=True,                        # Отображение суши
        landcolor='rgb(217, 217, 217)',       # Цвет суши — светло-серый
    ),
    height=600,  # Высота окна с картой в пикселях
    width=800    # Ширина окна с картой в пикселях
)

# Показываем финальную карту
fig.show()