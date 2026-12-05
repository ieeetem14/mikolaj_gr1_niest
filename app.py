import streamlit as st
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, Polygon, Ellipse
import random


st.set_page_config(page_title="Świąteczna Kartka", page_icon="🎄", layout="centered")

st.title("Interaktywna Kartka Świąteczna z Mikołajem")
st.write("Możesz dostosować liczbę płatków śniegu za pomocą suwaka poniżej!")

# Suwak do kontrolowania liczby płatków śniegu
liczba_platkow = st.slider("Liczba płatków śniegu", min_value=10, max_value=300, value=100, step=10)

# Przygotowanie obszaru rysowania
fig, ax = plt.subplots(figsize=(8, 8))
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.set_aspect('equal')
ax.set_facecolor('#183153')

# Zmienne określające kolory
czerwony = '#D62828'
bialy = 'white'
czarny = '#222222'
skora = '#F5CBA7'
zloty = '#FFD700'

# Funkcja rysująca koło
def rysuj_kolo(x, y, promien, kolor):
    ax.add_patch(Circle((x, y), promien, color=kolor))

# Funkcja rysująca prostokąt
def rysuj_prostokat(x, y, szerokosc, wysokosc, kolor):
    ax.add_patch(Rectangle((x, y), szerokosc, wysokosc, color=kolor))

# Pętla rysująca płatki śniegu
random.seed(42) # Stałe ziarno, aby śnieg nie skakał losowo przy każdej zmianie suwaka
for i in range(liczba_platkow):
    x = random.uniform(0, 10)
    y = random.uniform(0, 10)

    if i % 2 == 0:
        promien = 0.05
    else:
        promien = 0.025

    rysuj_kolo(x, y, promien, bialy)

# Śnieg na ziemi
rysuj_prostokat(0, 0, 10, 1.2, bialy)

# Worek prezentów
ax.add_patch(Ellipse((7.4, 3.8), 2.8, 3.5, color='#8B4513'))
rysuj_prostokat(7, 5.2, 0.8, 0.4, zloty)

# Buty
rysuj_prostokat(3.5, 1.2, 1.3, 0.7, czarny)
rysuj_prostokat(5.2, 1.2, 1.3, 0.7, czarny)

# Nogi
rysuj_prostokat(3.8, 1.8, 0.9, 1.5, czerwony)
rysuj_prostokat(5.3, 1.8, 0.9, 1.5, czerwony)

# Czerwony strój Mikołaja
ax.add_patch(Ellipse((5, 4), 3.6, 4.0, color=czerwony))

# Ręce
ax.add_patch(Ellipse((3.2, 4.3), 0.9, 2.4, angle=-25, color=czerwony))
ax.add_patch(Ellipse((6.8, 4.3), 0.9, 2.4, angle=25, color=czerwony))

# Rękawiczki
rysuj_kolo(2.8, 3.4, 0.4, czarny)
rysuj_kolo(7.2, 3.4, 0.4, czarny)

# Białe wykończenie stroju
rysuj_prostokat(3.7, 2.5, 2.6, 0.3, bialy)
rysuj_prostokat(4.8, 3.8, 0.4, 1.8, bialy)

# Pasek
rysuj_prostokat(3.3, 3.5, 3.4, 0.5, czarny)

# Klamra paska
rysuj_prostokat(4.6, 3.4, 0.8, 0.7, zloty)
rysuj_prostokat(4.8, 3.55, 0.4, 0.4, czarny)

# Głowa
rysuj_kolo(5, 6.6, 1.15, skora)

# Biała broda
ax.add_patch(Ellipse((5, 5.9), 2.0, 1.7, color=bialy))

# Oczy
rysuj_kolo(4.6, 6.8, 0.10, czarny)
rysuj_kolo(5.4, 6.8, 0.10, czarny)

# Policzki
rysuj_kolo(4.15, 6.5, 0.17, '#F08080')
rysuj_kolo(5.85, 6.5, 0.17, '#F08080')

# Nos
rysuj_kolo(5, 6.5, 0.20, '#E59866')

# Uśmiech
ax.plot([4.7, 5, 5.3], [6.15, 6.05, 6.15], color=czarny, linewidth=2)

# Czerwona czapka – wielokąt
czapka = Polygon([(3.8, 7.3), (4.7, 9.0), (6.2, 8.3), (6.1, 7.3)], color=czerwony)
ax.add_patch(czapka)

# Białe wykończenie czapki i pompon
rysuj_prostokat(3.7, 7.2, 2.6, 0.4, bialy)
rysuj_kolo(6.2, 8.3, 0.3, bialy)

# Guziki
for y in [4.3, 4.7, 5.1]:
    rysuj_kolo(5, y, 0.1, czarny)

# Świąteczny napis
ax.text(5, 9.5, 'Wesołych Świąt!', fontsize=24, color=zloty, fontweight='bold', ha='center')

# Ukrycie osi współrzędnych
ax.set_xticks([])
ax.set_yticks([])
for krawedz in ax.spines.values():
    krawedz.set_visible(False)

# Wyświetlenie rysunku w Streamlit
st.pyplot(fig)
