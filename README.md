# otree-pogpeg

oTree code of my experiments on homophily and in-group bias in transfer games.
The experiments are reported in:

- Öztürk Göktuna, B. and Yurdakurban, E. Ö. (2026). Homophily and in-group bias in pension game.
  *Humanities and Social Sciences Communications*, 13, 386. https://doi.org/10.1057/s41599-026-06744-9
- Öztürk Göktuna, B. and Yurdakurban, E. Ö. (2023). Transfer davranışında grup etkisi.
  *Marmara Üniversitesi İktisadi ve İdari Bilimler Dergisi*, 45(1), 1–20. https://doi.org/10.14780/muiibd.1317207

## Apps

Each app is one treatment. Participants are assigned to one of two colour groups.

| Prefix | Game |
|--------|------|
| `PEG`  | Pension game |
| `POG`  | Poverty game |

| Suffix | Treatment |
|--------|-----------|
| `cont`, `contN` | Control |
| `exo`  | Exogenous matching |
| `endo`, `endoL`, `endoR` | Endogenous matching: participants state how much they would pay to be matched with a member of their own group |

Apps that start with `T` are the Turkish versions that were used in the sessions, and apps that
start with `E` are the English versions. `settings.py` holds the session configurations.

## Run locally

```bash
pip install -r requirements.txt
otree devserver
```

The code was written for the oTree version in `requirements_base.txt` (apps with `models.py` and `pages.py`).

**The data are not included.** The participant-level data stay with the authors, in accordance with the ethics approval.

## Lisans / License

Özgün kod katkılarım **MIT**, özgün metinlerim ve yaratıcı içeriklerim **CC BY 4.0** kapsamındadır. Üçüncü taraf içerikler kendi koşullarını korur. [Kapsam ve tam metinler](LICENSE.md).

My original code contributions are licensed under **MIT**; my original text and creative content under **CC BY 4.0**. Third-party material retains its own terms. See [scope and full texts](LICENSE.md).
