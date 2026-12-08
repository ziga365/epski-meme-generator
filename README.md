
# Epski Generator Jazjazev

Generator omogoča preprosto generiranje jazjazev v klasičnem formatu zgornjega in spodnjega teksta, lokalno znotraj Docker kontejnerja.


## Funkcionalnosti

- Nalaganje poljubne slike preko spletnega obrazca
- Vnos zgornjega in spodnjega teksta
- Izbira med tremi pisavami (Impact, Comic Sans, Papyrus)
- Možnost "deepfry" efekta

## Uporaba

Kloniranje projekta

```bash
  git clone https://github.com/ziga365/epski-meme-generator
```

Premik v kloniran projekt

```bash
  cd epski-meme-generator
```

Izgradnja Docker kontejnerja

```bash
  docker build -t meme-generator .
```

Zagon Docker kontejnerja

```bash
  docker run -p 5001:5000 meme-generator
```
generator bo začel teči na vseh mrežnih vmesnikih računalnika, na vratih 5001.


## Dostop do aplikacije

Ko kontejner teče, odprite brskalnik na:

http://localhost:5001

Za ustavitev pritisnite `Ctrl+C` v terminalu, kjer kontejner teče.
## Demo

![Demo generatorja](static/demo.gif)