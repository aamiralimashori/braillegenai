# BraillePlayAI

**MUET · Final-year team project · 2024–2025**

Our team developed a tutor for Braille learners with support from EPICS in IEEE. I helped set up and test the prototype. Our project placed second at the departmental final-year exhibition.

**[Try the Braille alphabet in your browser](https://aamiralimashori.pages.dev/demos/brailleplayai/)** · [Project overview](https://aamiralimashori.pages.dev/projects/brailleplayai/)

The public examples are independent teaching exercises. The original implementation, research materials and learner data remain private.

## Try a feedback check

The separate offline exercise uses invented words and readings. Open [demo.html](demo.html) locally or run the Python replay with Python 3.10 or later.

## A small experiment

```sh
python feedback_check.py
python -m unittest -v
python -m doctest -v feedback_check.py
```

The [eight sample cases](cases.csv) illustrate how a feedback rule can be wrong. They do not measure the performance of the original tutor.

[All live demos](https://aamiralimashori.pages.dev/demos/) · [My portfolio](https://aamiralimashori.pages.dev/)
