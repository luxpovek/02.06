# analyzer.py — анализ данных через pandas
import pandas as pd
from config import SNAPSHOT_1


def load_data(filepath: str) -> pd.DataFrame:
    """
    Загрузить CSV, выполнить базовую очистку и вывести сводку.
    Аргументы:
        filepath — путь к CSV-файлу
    Возвращает очищенный DataFrame.
    """
    df = pd.read_csv(filepath)
    print(f'\n[i] Загружено {len(df)} строк, {len(df.columns)} колонок')
    print(f'[i] Колонки: {list(df.columns)}')
    print(f'[i] Пропущенные значения:\n{df.isnull().sum()}')

    df['category'] = df['category'].fillna('Unknown')
    df['price']    = pd.to_numeric(df['price'],  errors='coerce').fillna(0.0)
    df['rating']   = pd.to_numeric(df['rating'], errors='coerce').fillna(0).astype(int)
    return df


def top_by_category(df: pd.DataFrame, cat_col: str, n: int = 5) -> pd.Series:
    """
    Топ-N категорий по количеству записей.
    Аргументы:
        df      — DataFrame с данными
        cat_col — имя категориального столбца
        n       — количество топ-позиций
    Возвращает Series с топ-N значениями и их частотами.
    """
    top = df[cat_col].value_counts().head(n)
    print(f'\n=== Топ-{n} по полю «{cat_col}» ===')
    print(top.to_string())
    return top


def mean_by_category(df: pd.DataFrame, cat_col: str, num_col: str) -> pd.Series:
    """
    Среднее числового поля в разбивке по категории.
    Аргументы:
        df      — DataFrame
        cat_col — группирующий столбец
        num_col — числовой столбец для агрегации
    Возвращает Series с средними значениями, отсортированными по убыванию.
    """
    means = df.groupby(cat_col)[num_col].mean().sort_values(ascending=False)
    print(f'\n=== Среднее «{num_col}» по «{cat_col}» ===')
    print(means.round(2).to_string())
    return means


def descriptive_stats(df: pd.DataFrame, num_col: str) -> pd.Series:
    """
    Описательная статистика числового поля (count/mean/std/min/max/quartiles).
    Аргументы:
        df      — DataFrame
        num_col — имя числового столбца
    Возвращает Series с основными статистиками.
    """
    stats = df[num_col].describe()
    print(f'\n=== Описательная статистика «{num_col}» ===')
    print(stats.round(2).to_string())
    return stats


def correlation_analysis(df: pd.DataFrame, col1: str, col2: str) -> float:
    """
    Коэффициент корреляции Пирсона между двумя числовыми полями.
    Аргументы:
        df   — DataFrame
        col1 — первый столбец
        col2 — второй столбец
    Возвращает значение r (от -1 до 1).
    """
    r = df[[col1, col2]].corr().iloc[0, 1]
    print(f'\n=== Корреляция {col1} ↔ {col2}: r = {r:.3f} ===')
    if   abs(r) > 0.7: print('  → Сильная зависимость')
    elif abs(r) > 0.4: print('  → Умеренная зависимость')
    else:              print('  → Слабая или отсутствует')
    return r


def top_n_records(df: pd.DataFrame, sort_col: str, n: int = 10) -> pd.DataFrame:
    """
    Топ-N записей по числовому полю.
    Аргументы:
        df       — DataFrame
        sort_col — столбец для сортировки
        n        — количество записей
    Возвращает DataFrame с топ-N строками.
    """
    top = df.nlargest(n, sort_col)
    print(f'\n=== Топ-{n} по «{sort_col}» ===')
    print(top[['title', 'category', sort_col]].to_string(index=False))
    return top


def run_analysis(filepath: str = SNAPSHOT_1) -> dict:
    """
    Запустить полный анализ: загрузка, очистка, все аналитические функции.
    Аргументы:
        filepath — путь к CSV
    Возвращает словарь с результатами всех функций.
    """
    df           = load_data(filepath)
    top_cats     = top_by_category(df, 'category', n=5)
    mean_price   = mean_by_category(df, 'category', 'price')
    mean_rating  = mean_by_category(df, 'category', 'rating')
    price_stats  = descriptive_stats(df, 'price')
    rating_stats = descriptive_stats(df, 'rating')
    corr_pr      = correlation_analysis(df, 'price', 'rating')
    top_books    = top_n_records(df, 'price', n=10)
    return {
        'df':           df,
        'top_cats':     top_cats,
        'mean_price':   mean_price,
        'mean_rating':  mean_rating,
        'price_stats':  price_stats,
        'rating_stats': rating_stats,
        'corr_pr':      corr_pr,
        'top_books':    top_books,
    }


if __name__ == '__main__':
    results = run_analysis()
