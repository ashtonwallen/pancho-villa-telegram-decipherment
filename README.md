# Two coded telegrams from the Pancho Villa correspondence

Ashton Allen · November 21, 2026

Proposed readings for two 1914 telegrams that use the same numerical cipher. The reconstructed key covers 17 of 18 coded words in March and 7 of 10 in June. Both are listed in [Cyphersolver entry 1462](https://cyphersolver.com/solve/1462.html). The catalogue's reading grades are pending.

## March 3, 1914 — Francisco Villa to Federico González Garza

Villa tells González Garza what to say if asked about Gustav Bauch. The account he gives is that Bauch was released in Ciudad Juárez and his whereabouts were unknown. Villa also wants the imprisonment and release entered in the official record. The message falls between Villa's March 2 account to Carranza and Isidro Fabela's March 4 account to U.S. Consul Frederick Simpich. It establishes what Villa wanted his aide to say. Bauch's fate remains unresolved here. [March telegram and reply](context/march-bauch-verification.md) · [Published diplomatic correspondence](https://www.antorcha.net/biblioteca_virtual/historia/diplomatica/23.html)

Six complete words read before any values were assigned from the March message. With those assignments, the key accounts for all 86 number groups as a consistency check. The 17-word count excludes `DA`, read provisionally as `d[e]`. Contemporary sources identify the decoded surname `BAUCHE` as Gustav Bauch.

## June 15, 1914 — Fidel Ávila to Francisco Villa

Ávila recommends that General Manuel Chao accompany Villa on the campaign. The proposed reading warns that someone, possibly Terrazas, underestimates the danger posed by the general's coming.

The preferred reading accounts for 49 of 51 groups. Values `33` and `37` remain open. Six complete words read under either proposed value for `99`. The 7-of-10 count excludes `Chao`, `campaña` and the proposed `Terrazas`. [June transcription, translation and value sources](june-telegram.md)

## How the key was checked

- The pencilled reading on the June telegram supplied the first values. Matching tens-digit rows recovered `GENERAL` beyond those notes.
- Two May telegrams independently read `AL ING. BONILLA`.
- The March telegram supplied `39=T` in `LIBERTAD` and `31=S` in `SABE SU PARADERO`. Both assignments also fit the June text.
- The June front and reverse and the March ciphertext were compared with the CEHM scans. The original key has yet to turn up.

## Run the check

Use Python 3.10 or later. The script uses the standard library.

```sh
python -X utf8 decode.py
```

[Saved output](decode-result.json) lists each group, the evidence for the June values and the readings and counts by word. [Research notes](RESEARCH_STATUS.txt) link to the scans and describe the prior-publication search.

OpenAI Codex assisted with archival search, transcription and computational checks.
