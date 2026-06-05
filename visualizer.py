# visualizer.py — создание графиков через matplotlib
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import pandas as pd
import os
from config import OUTPUT_DIR, SOURCE_NAME

plt.rcParams.update({
    'font.family':       'DejaVu Sans',
    'font.size':         11,
    'figure.dpi':        120,
    'axes.spines.top':   False,
    'axes.spines.right': False,
})

COLORS = ['#0E7490','#06B6D4','#22D3EE','#67E8F9','#A5F3FC',
          '#4338CA','#6366F1','#818CF8','#A5B4FC','#C7D2FE']


def plot_bar_top_categories(top_cats: pd.Series, title: str = None) -> str:
    """
    Горизонтальный bar chart — топ-N категорий по количеству книг.
    Аргументы:
        top_cats — Series с категориями и их частотами
        title    — заголовок графика (необязательно)
    Возвращает путь к сохранённому PNG.
    """
    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.barh(top_cats.index, top_cats.values,
                   color=COLORS[:len(top_cats)], edgecolor='white', height=0.6)
    for bar in bars:
        ax.text(bar.get_width() + 0.1, bar.get_y() + bar.get_height() / 2,
                f'{int(bar.get_width())}', va='center', ha='left', fontsize=10)
    ax.set_xlabel('Количество книг')
    ax.set_title(title or f'Топ-5 жанров по числу книг — {SOURCE_NAME}', pad=15)
    ax.invert_yaxis()
    ax.xaxis.set_major_locator(ticker.MaxNLocator(integer=True))
    plt.tight_layout()
    path = os.path.join(OUTPUT_DIR, 'bar_chart.png')
    fig.savefig(path, bbox_inches='tight')
    plt.close(fig)
    print(f'[✓] Сохранён: {path}')
    return path


def plot_pie_categories(top_cats: pd.Series) -> str:
    """
    Круговая диаграмма долей жанров среди топ-N категорий.
    Аргументы:
        top_cats — Series с категориями и их частотами
    Возвращает путь к сохранённому PNG.
    """
    fig, ax = plt.subplots(figsize=(8, 8))
    wedges, texts, autotexts = ax.pie(
        top_cats.values,
        labels=top_cats.index,
        autopct='%1.1f%%',
        colors=COLORS[:len(top_cats)],
        startangle=140,
        wedgeprops={'edgecolor': 'white', 'linewidth': 2},
        pctdistance=0.8,
    )
    for t in autotexts:
        t.set_fontsize(10)
        t.set_fontweight('bold')
    ax.set_title(f'Доля жанров в каталоге — {SOURCE_NAME}', pad=20)
    plt.tight_layout()
    path = os.path.join(OUTPUT_DIR, 'pie_chart.png')
    fig.savefig(path, bbox_inches='tight')
    plt.close(fig)
    print(f'[✓] Сохранён: {path}')
    return path


def plot_bar_mean_price(mean_price: pd.Series, top_n: int = 8) -> str:
    """
    Горизонтальный bar chart — средняя цена книг по жанрам (топ-N).
    Аргументы:
        mean_price — Series со средними ценами по категориям
        top_n      — количество категорий для отображения
    Возвращает путь к сохранённому PNG.
    """
    data = mean_price.head(top_n)
    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.barh(data.index, data.values,
                   color=COLORS[:len(data)], edgecolor='white', height=0.6)
    for bar in bars:
        ax.text(bar.get_width() + 0.2, bar.get_y() + bar.get_height() / 2,
                f'£{bar.get_width():.2f}', va='center', ha='left', fontsize=9)
    ax.set_xlabel('Средняя цена (£)')
    ax.set_title(f'Средняя цена книги по жанру (топ-{top_n}) — {SOURCE_NAME}', pad=15)
    ax.invert_yaxis()
    plt.tight_layout()
    path = os.path.join(OUTPUT_DIR, 'bar_mean_price.png')
    fig.savefig(path, bbox_inches='tight')
    plt.close(fig)
    print(f'[✓] Сохранён: {path}')
    return path


def plot_scatter(df: pd.DataFrame, x_col: str, y_col: str) -> str:
    """
    Scatter plot для визуализации корреляции двух числовых полей.
    Аргументы:
        df    — DataFrame с данными
        x_col — имя столбца для оси X
        y_col — имя столбца для оси Y
    Возвращает путь к сохранённому PNG.
    """
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.scatter(df[x_col], df[y_col], alpha=0.6, color=COLORS[0],
               edgecolors='white', linewidth=0.5, s=60)
    ax.set_xlabel('Рейтинг (звёзды)')
    ax.set_ylabel('Цена (£)')
    ax.set_title(f'Корреляция: рейтинг ↔ цена — {SOURCE_NAME}', pad=15)
    ax.xaxis.set_major_locator(ticker.MaxNLocator(integer=True))
    plt.tight_layout()
    path = os.path.join(OUTPUT_DIR, f'scatter_{x_col}_{y_col}.png')
    fig.savefig(path, bbox_inches='tight')
    plt.close(fig)
    print(f'[✓] Сохранён: {path}')
    return path
