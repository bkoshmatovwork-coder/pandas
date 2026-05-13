import pandas as pd
import numpy as np

def generate_data():
    np.random.seed(42)
    n_records = 150

    dates = pd.date_range(end='2025-03-10', periods=10, freq='D')
    date_column = np.random.choice(dates, n_records)

    products = {
        'Ноутбук': 'Электроника',
        'Смартфон': 'Электроника',
        'Наушники': 'Аксессуары',
        'Мышь': 'Аксессуары',
        'Клавиатура': 'Аксессуары',
        'Монитор': 'Электроника',
        'Чехол': 'Аксессуары',
        'Зарядка': 'Аксессуары'
    }

    product_column = np.random.choice(list(products.keys()), n_records)
    category_column = [products[p] for p in product_column]

    price_map = {
        'Ноутбук': 70000, 'Смартфон': 40000, 'Монитор': 25000,
        'Клавиатура': 3000, 'Наушники': 4000, 'Мышь': 1500,
        'Чехол': 800, 'Зарядка': 1200
    }

    base_prices = [price_map[p] for p in product_column]
    price_column = np.round([p * np.random.uniform(0.8, 1.2) for p in base_prices], 0)

    quantity_column = np.random.choice(
        [1, 1, 1, 2, 2, 3, 4, 5, 10],
        n_records,
        p=[0.3, 0.2, 0.2, 0.1, 0.05, 0.05, 0.03, 0.02, 0.05]
    )

    cities = ['Москва', 'СПб', 'Казань', 'Новосибирск', 'Екатеринбург', 'Нижний Новгород']
    city_column = np.random.choice(cities, n_records, p=[0.4, 0.2, 0.1, 0.1, 0.1, 0.1])

    df = pd.DataFrame({
        'transaction_id': range(1, n_records + 1),
        'date': date_column,
        'product': product_column,
        'category': category_column,
        'price': price_column,
        'quantity': quantity_column,
        'customer_city': city_column
    })

    df.loc[10, 'price'] = 0
    df.loc[25, 'quantity'] = -1

    df_clean = df[(df['price'] > 0) & (df['quantity'] > 0)]

    return df_clean