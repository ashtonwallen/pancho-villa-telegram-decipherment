# Two coded telegrams from the Pancho Villa correspondence

Ashton Wallen · November 21, 2026

These two telegrams from 1914 use the same numeric cipher. The working key was reconstructed from a partial pencil reading on the June telegram, then checked against two May telegrams and extended using the March telegram. This repository gives the proposed readings for [Cyphersolver catalogue entry 1462](https://cyphersolver.com/solve/1462.html).

## March 3, 1914 · Francisco Villa to Federico González Garza

Villa asks González Garza to say, if questioned, that Gustav Bauch had been released in Ciudad Juárez and that his whereabouts were unknown. He also asks him to make sure the imprisonment and release are officially on record. This internal instruction falls between Villa's March 2 account to Carranza and Isidro Fabela's March 4 account to U.S. Consul Frederick Simpich. The telegram concerns the account Villa directed his aide to give. Bauch's actual fate requires separate evidence. [March telegram and reply](context/march-bauch-verification.md) · [Published diplomatic correspondence](https://www.antorcha.net/biblioteca_virtual/historia/diplomatica/23.html)

The reading accounts for all 86 numeric groups. The decoded surname is `BAUCHE`, identified as Gustav Bauch from contemporary sources. The literal `DA` in the opening phrase is shown as `d[e]` in the Spanish reading.

## June 15, 1914 · Fidel Ávila to Francisco Villa

Ávila recommends that General Manuel Chao accompany Villa on the campaign and warns that someone, probably Terrazas, underestimates the danger posed by the general's coming. The proposed reading accounts for 49 of 51 numeric groups. The uncertain values `33` and `37` are left in the key output. The literal opening `CAO` and the alternative reading `CHAO` are discussed separately. [June transcription and translation](june-telegram.md)

## Reproduce the readings

Run `python -X utf8 decode.py` with Python 3.10 or newer. The script uses only the standard library. Its [saved output](decode-result.json) contains the numeric groups, reconstructed mappings, and independent checks. The [research notes](RESEARCH_STATUS.txt) give the source scans, scope of the prior-publication search, and the case for each uncertain assignment.

The June pencil words are the starting point. Matching tens-digit rows recover `GENERAL` beyond the pencil notes. The two May telegrams independently read `AL ING. BONILLA`, and the March letter supplies `39=T` in `LIBERTAD` and `31=S` in `SABE SU PARADERO`. These last two assignments also apply to the June text. The original archival key has yet to be located.

I used OpenAI Codex for archival search, transcription assistance, and computational checks. The original scans are linked at the archive.
