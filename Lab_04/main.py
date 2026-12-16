# Лабораторна робота №4. Дослідження та візуалізація даних за допомогою Python
# Варіант: 3
# Виконав: Мерзлікін Микита Олегович, КН-226с

import csv
import io
import json
import zipfile
from pathlib import Path
from urllib.request import urlopen, Request
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

N = ord('М') % 3 + 1
print('Номер варіанта:', N)

def read_column(filename, column):
    with open(filename, encoding='utf-8-sig', newline='') as file:
        reader = csv.reader(file)
        header = next(reader)
        index = header.index(column)
        values = [row[index] for row in reader if row]
    if column == 'date':
        return np.array(values, dtype='datetime64[D]')
    try:
        return np.array(values, dtype=np.int64)
    except ValueError:
        try:
            return np.array(values, dtype=float)
        except ValueError:
            return np.array(values)

def load_arrays(filename):
    dates = read_column(filename, 'date')
    days = read_column(filename, 'day')
    apc = read_column(filename, 'APC')
    order = np.argsort(dates)
    dates, days, apc = dates[order], days[order], apc[order]
    if len(dates) < 2 or np.any(np.diff(dates) != np.timedelta64(1, 'D')):
        raise ValueError('Для розрахунку добових втрат потрібні послідовні дати без пропусків.')
    return dates, days, apc

def daily_losses(apc):
    return np.diff(apc)

def top_five(losses):
    return np.sort(losses)[::-1][:5]

def summer_losses(dates, losses):
    start = np.datetime64('2024-06-01')
    end = np.datetime64('2024-09-01')
    mask = (dates >= start) & (dates < end)
    if np.count_nonzero(mask) != 92:
        raise ValueError('Набір даних не містить усіх 92 днів літа 2024 року.')
    return int(np.sum(losses[mask]))

def average_losses(days, losses):
    mask = (days >= 100) & (days <= 500)
    if np.count_nonzero(mask) != 401:
        raise ValueError('Набір даних не містить усіх днів від 100 до 500.')
    return float(np.mean(losses[mask]))

def plot_losses(dates, losses, filename='apc_losses_200_days.png'):
    if len(losses) < 200:
        raise ValueError('Для графіка потрібно не менше 200 добових значень.')
    fig, ax = plt.subplots(figsize=(16, 8), dpi=100)
    ax.plot(dates[-200:], losses[-200:], color='tab:blue', linestyle='--',
            linewidth=1.5, label='Добові втрати БТР')
    ax.set_title('Втрати БТР за останні 200 днів набору даних')
    ax.set_xlabel('Дата')
    ax.set_ylabel('Кількість одиниць')
    ax.xaxis.set_major_locator(mdates.AutoDateLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%d.%m.%Y'))
    ax.grid(True, color='gray', linestyle=':', alpha=0.6)
    ax.legend()
    fig.autofmt_xdate()
    fig.tight_layout()
    fig.savefig(filename, dpi=100, bbox_inches='tight')
    plt.show()
    return fig

import tempfile

with tempfile.TemporaryDirectory() as tmp:
    test_file = Path(tmp) / 'test.csv'
    test_file.write_text('date,day,APC\n2022-02-25,2,10\n2022-02-26,3,12\n2022-02-27,4,15\n', encoding='utf-8')
    d, day, a = load_arrays(test_file)
    assert np.array_equal(a, [10, 12, 15])
    assert np.array_equal(day, [2, 3, 4])
    assert np.array_equal(daily_losses(a), [2, 3])
assert np.array_equal(top_five(np.array([1, 7, 3, 9, 2, 8])), [9, 8, 7, 3, 2])
assert summer_losses(np.arange('2024-06-01', '2024-09-01', dtype='datetime64[D]'), np.ones(92, dtype=int)) == 92
assert average_losses(np.arange(1, 601), np.full(600, 5)) == 5.0
print('6 перевірок успішно пройдено.')

FILE = Path(__file__).resolve().parent / 'russia_losses_equipment.csv'
KAGGLE = 'https://www.kaggle.com/api/v1/datasets/download/piterfm/2022-ukraine-russian-war'
GITHUB = 'https://raw.githubusercontent.com/PetroIvaniuk/2022-Ukraine-Russia-War-Dataset/main/data/russia_losses_equipment.json'

def download_bytes(url):
    request = Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urlopen(request, timeout=45) as response:
        return response.read()

if FILE.exists():
    print('Джерело: наявний локальний CSV')
else:
    try:
        with zipfile.ZipFile(io.BytesIO(download_bytes(KAGGLE))) as archive:
            matches = [name for name in archive.namelist() if Path(name).name == FILE.name]
            FILE.write_bytes(archive.read(matches[0]))
        print('Джерело: Kaggle')
    except Exception as kaggle_error:
        print('Kaggle недоступний. Спроба використати GitHub автора.')
        try:
            records = json.loads(download_bytes(GITHUB))
            fields = list(dict.fromkeys(key for row in records for key in row))
            with FILE.open('w', encoding='utf-8', newline='') as file:
                writer = csv.DictWriter(file, fieldnames=fields)
                writer.writeheader()
                writer.writerows(records)
            print('Джерело: GitHub автора (JSON перетворено на CSV)')
        except Exception as github_error:
            raise RuntimeError('Завантажте russia_losses_equipment.csv з Kaggle вручну, додайте файл у робочу папку та запустіть цю комірку повторно.') from github_error

dates, days, apc = load_arrays(FILE)
print('Період:', dates[0], '—', dates[-1])
print('Кількість записів:', len(apc))
print('Перші 10 накопичених значень APC:', apc[:10])

losses = daily_losses(apc)
loss_dates = dates[1:]
loss_days = days[1:]
print('Завдання 3. Перші 10 добових значень:', losses[:10])
print('Останні 10 добових значень:', losses[-10:])
print('Кількість добових значень:', losses.size)
print('Завдання 4. П’ять найбільших добових втрат:', top_five(losses))

print('Завдання 5. Втрати БТР влітку 2024 року:', summer_losses(loss_dates, losses))
print(f'Завдання 6. Середні втрати за 100–500 дні: {average_losses(loss_days, losses):.2f} од./добу')

fig = plot_losses(loss_dates, losses, FILE.parent / 'apc_losses_200_days.png')
print('Зображення збережено: apc_losses_200_days.png')
