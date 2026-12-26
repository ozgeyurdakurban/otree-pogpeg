# otree-pogpeg

oTree code of my experiments on homophily and in-group bias in two transfer games, the
pension game and the poverty game. The experiments are from my MA thesis at Galatasaray
University (advisor: Bilge Öztürk Göktuna) and are reported in:

- Öztürk Göktuna, B. and Yurdakurban, E. Ö. (2026). Homophily and in-group bias in pension game.
  *Humanities and Social Sciences Communications*, 13, 386. https://doi.org/10.1057/s41599-026-06744-9
- Öztürk Göktuna, B. and Yurdakurban, E. Ö. (2023). Transfer davranışında grup etkisi
  [Group effects in transfer behavior]. *Marmara Üniversitesi İktisadi ve İdari Bilimler Dergisi*,
  45(1), 1–20. https://doi.org/10.14780/muiibd.1317207

## The games

In both games a Decider has 9 units and a Receiver has 1 unit. The Decider chooses an integer
transfer between 0 and 7. Every player is Decider in one period and Receiver in another, and the
payoff is the product of the consumption in the two periods:
`(9 - transfer made) × (1 + transfer received)`. Each session has 10 rounds.

- **Pension game (`PEG`).** Eight players, P1 to P8, play in a sequence that mimics overlapping
  generations. Each player gives a transfer to the player before and receives a transfer from the
  player after. P1 is only a Receiver. P8 is only a Decider and receives the average of the
  earlier transfers, rounded up.
- **Poverty game (`POG`).** Two players are matched. One is the Decider in the first period and
  the other in the second period.

## Treatments

Each app is one treatment of one game.

| App | Treatment | Description |
|-----|-----------|-------------|
| `PEGcont`, `POGcont` | CONT | No groups. Partners are matched randomly, and players see the earlier transfers. |
| `POGcontN` | CONT without information | As CONT, but players are not told the transfers until the end of the round. The second mover states the transfer he or she expects to receive. |
| `PEGexo`, `POGexo` | EXO | Participants are randomly divided into two groups, RED and BLUE. Matching is random, and players see the group of their partner. |
| `POGendo` | ENDO | As EXO, but before the transfers each participant states a willingness to pay (WTP) to be matched with a partner from the same group. |
| `PEGendoL` | ENDO-L | ENDO in the pension game. The WTP is for the partner to whom the participant gives a transfer. |
| `PEGendoR` | ENDO-R | ENDO in the pension game. The WTP is for the partner from whom the participant receives a transfer. |

In the ENDO treatments the WTP is compared with a randomly drawn number, a variant of the
Becker–DeGroot–Marschak mechanism. A participant whose WTP is high enough is matched with a
partner from the same group, and otherwise the matching is random. The matching code is in
`assign_groups` in the `models.py` of each ENDO app.

Apps that start with `T` are the Turkish versions that were used in the sessions. Apps that
start with `E` are the English versions. After the game, participants answer a questionnaire on
socio-demographic characteristics and risk preferences.

## Sessions

The experiment was deployed on Heroku. The sessions were run between May 2020 and May 2022, in
the laboratory or online. Earnings were paid at 5 kuruş per point plus a participation fee of
10 TL (`settings.py`). The protocol was approved by the Ethics Committee of Galatasaray
University (decision no. 2392).

## Run locally

```bash
pip install -r requirements.txt
otree devserver
```

The code was written for the oTree version in `requirements_base.txt`, with `models.py` and
`pages.py` in each app.

**The data are not included.** The participant-level data stay with the authors, in accordance
with the ethics approval.

## Lisans / License

Özgün kod katkılarım **MIT**, özgün metinlerim ve yaratıcı içeriklerim **CC BY 4.0** kapsamındadır. Üçüncü taraf içerikler kendi koşullarını korur. [Kapsam ve tam metinler](LICENSE.md).

My original code contributions are licensed under **MIT**; my original text and creative content under **CC BY 4.0**. Third-party material retains its own terms. See [scope and full texts](LICENSE.md).
