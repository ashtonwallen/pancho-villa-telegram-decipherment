# Two coded telegrams from the Pancho Villa correspondence

Ashton Allen · November 21, 2026

These two telegrams from 1914 use the same numeric cipher. The working key was reconstructed from a partial pencil reading on the June telegram, then checked against two May telegrams and extended using the March telegram. This repository gives the proposed readings for [Cyphersolver catalogue entry 1462](https://cyphersolver.com/solve/1462.html).

## March 3, 1914 · Francisco Villa to Federico González Garza

Villa asks González Garza to say, if questioned, that Gustav Bauch had been released in Ciudad Juárez and that his whereabouts were unknown. He also asks him to make sure the imprisonment and release are officially on record. This internal instruction falls between Villa's March 2 account to Carranza and Isidro Fabela's March 4 account to U.S. Consul Frederick Simpich. The telegram concerns the account Villa directed his aide to give. Bauch's actual fate requires separate evidence. [March telegram and reply](context/march-bauch-verification.md) · [Published diplomatic correspondence](https://www.antorcha.net/biblioteca_virtual/historia/diplomatica/23.html)

The March-fitted key accounts for all 86 numeric groups as a consistency check. It supports **17 of 18 cipher-bearing words**, with `DA` → `d[e]` counted as a hole. The decoded surname is `BAUCHE`, identified as Gustav Bauch from contemporary sources. Six complete words read before any March-specific assignments.

## June 15, 1914 · Fidel Ávila to Francisco Villa

Ávila recommends that General Manuel Chao accompany Villa on the campaign and warns that someone, possibly Terrazas, underestimates the danger posed by the general's coming. The preferred reading supports **7 of 10 cipher-bearing words**, with `Chao`, `campaña`, and proposed `Terrazas` counted as holes. Six words read under both alternatives for `99`. The key assigns 49 of 51 numeric groups, leaving `33` and `37` open. [Complete June transcription, translation and value sources](june-telegram.md)

## Reproduce the readings

Run `python -X utf8 decode.py` with Python 3.10 or newer. The script uses only the standard library. Its [saved output](decode-result.json) contains the numeric groups, each June value's evidence, and word-level readings and counts. The [research notes](RESEARCH_STATUS.txt) give the source scans and the scope of the prior-publication search. The June front and reverse and the March cipher were checked against the CEHM images. Catalogue reading grades remain pending.

The June pencil words are the starting point. Matching tens-digit rows recover `GENERAL` beyond the pencil notes. The two May telegrams independently read `AL ING. BONILLA`, and the March letter supplies `39=T` in `LIBERTAD` and `31=S` in `SABE SU PARADERO`. These last two assignments also apply to the June text. The original archival key has yet to be located.

I used OpenAI Codex for archival search, transcription assistance, and computational checks. The original scans are linked at the archive.
