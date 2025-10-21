# Codul Bokeh pas cu pas, exact ca Alex în fluxul său:

# Importăm instrumente: figure, show, output_file, ColumnDataSource.
# (Reprezentare grafică, afișare, salvare – și clase și funcții speciale de tip „sticlă” pentru date)

# Încărcăm date din fișierul books.csv.
# (O bibliotecă veche și bună, plină de povești ascunse)

# Calculăm secolul pentru fiecare carte.
# (Puțină magie matematică pentru a afla dacă o carte este un „copil al secolului XX” sau un „erou al secolului XIX”. astype("Int64") păstrează compatibilitatea dacă avem și valori goale)

# Calculăm notele medii pe secole.
# (Cine este cel mai important? Autorii clasici sau contemporanii? Grupăm pe secole, facem media notelor și returnăm totul într-un format lizibil. Perfect pentru desen!)

# Îi spunem lui Bokeh unde să salveze diagrama output_file("line_chart.html")
# („Hei, Bokeh, când desenezi – salvează ca fișier HTML ca să putem da clic pe ea!”)

# Convertim datele într-un format pe care Bokeh îl înțelege (source = ColumnDataSource).
# (Bokeh nu „înțelege” un DataFrame obișnuit. De aceea îl încadrăm în propria sa versiune – ColumnDataSource)

# Creăm o pânză goală pentru desen (figure).
# (Definim cum va arăta diagrama: titluri, dimensiune, axe… Deocamdată nu există instrumente deasupra – vizualizare curată)

# Desenăm o linie (p.line()) și adăugăm puncte (p.circle()).
# (Mai întâi se trasează linia care leagă toate punctele (notele medii pe secole). Apoi punem și punctele – pentru că vizual este mai ușor să „captăm” fiecare valoare)

# Afișăm diagrama în browser folosind show().
# (Apăsăm ENTER – și, ca prin magie, diagrama noastră interactivă se deschide în browser!)

 






from bokeh.plotting import figure, show, output_file
from bokeh.models import ColumnDataSource

import pandas as pd

df = pd.read_csv("books.csv")

df["published_century"] = ((df["year_published"] - 1) // 100 + 1).astype("Int64")

avg_rating_by_century = (
    df.groupby("published_century")["rating"].mean().reset_index()
)

# define output
output_file("line_chart.html")

# prepare data for Bokeh
source = ColumnDataSource(avg_rating_by_century)

# create figure
p = figure(title="Average Book Rating by Century",
           x_axis_label='Century',
           y_axis_label='Average rating',
           width=1000, height=600, toolbar_location=None)

# draw line and dots
p.line(x='published_century', y='rating', source=source, line_width=2)
p.circle(x='published_century', y='rating', size=8, source=source, color="navy", alpha=0.6)

# show
show(p)