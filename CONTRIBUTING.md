# Bidra / Contributing

Vet du om et norsk bug bounty-, VDP- eller responsible disclosure-program som mangler, eller er noe i listen feil? Flott!

Know of a Norwegian bug bounty, VDP or responsible disclosure program that's missing, or something in the list that's wrong? Great!

## Slik gjør du det / How to do it

1. Rediger [`programs.yaml`](programs.yaml). **Ikke** rediger tabellene eller Hall of Fame-listen i `README.md` direkte, de genereres automatisk når endringen er inne på `main`.
   Edit [`programs.yaml`](programs.yaml). **Do not** edit the tables or the Hall of Fame list in `README.md` directly, they are generated automatically once the change lands on `main`.
2. Send en pull request. Beskrivelsen av feltene står øverst i `programs.yaml`.
   Send a pull request. Field descriptions are at the top of `programs.yaml`.
3. En sjekk kjører på pull requesten og sier fra hvis noe mangler eller har feil verdi.
   A check runs on the pull request and flags anything missing or invalid.

Eksempel på en oppføring / Example entry:

```yaml
- name: Oda
  url: https://oda.com
  platform: yeswehack
  visibility: private-known
  type: bug-bounty
  rewards: [money]
  security_txt: https://oda.com/.well-known/security.txt
  launched: 2022-04
  source: https://oda.com/.well-known/security.txt
  source_name: security.txt
  comment: Opptil 3000 euro. Be om invitasjon via security@oda.com. / Up to 3,000 euros. Request an invite at security@oda.com.
```

Bruk `status: paused` når plattformen oppgir at programmet er satt på pause. Er et program stengt? Sett `status: closed` i stedet for å fjerne oppføringen.

Use `status: paused` when the platform lists a pause. Is a program closed? Set `status: closed` instead of removing the entry.

Har du ikke lyst til å lage en pull request? [Opprett et issue](../../issues/new/choose) med lenke til programmet, så tar noen seg av resten.

Don't want to open a pull request? [Open an issue](../../issues/new/choose) with a link to the program, and someone will take it from there.

## Hva hører hjemme i listen? / What belongs in the list?

- Program hos norske selskap, eller norske datterselskap/merkevarer av utenlandske selskap, oppgi da eier som `name` og merkevaren som `unit`.
  Programs run by Norwegian companies, or by Norwegian subsidiaries/brands of foreign companies, list the owner as `name` and the brand as `unit`.
- Både betalte bug bounty-program og responsible/vulnerability disclosure-program uten dusør (`type: rdp` eller `type: vdp`).
  Both paid bug bounty programs and free responsible/vulnerability disclosure programs (`type: rdp` or `type: vdp`).
- Virksomheter uten formell policyside, men som i det minste tar imot rapporter via en publisert `security.txt` eller en oppgitt sikkerhetskontakt (`type: contact-only`).
  Organizations with no formal policy page, but that at least accept reports via a published `security.txt` or a stated security contact (`type: contact-only`).
- Private program bare hvis eksistensen er offentlig kjent (`visibility: private-known`) og du kan oppgi en kilde. Er programmet hemmelig, utelat `name` og sett `visibility: undisclosed`.
  Private programs only if their existence is publicly known (`visibility: private-known`) and you can cite a source. If the program is secret, omit `name` and set `visibility: undisclosed`.
- Ikke legg til en virksomhet bare fordi du synes de *burde* hatt et program. De må faktisk ha en publisert kanal for rapportering.
  Don't add an organization just because you think they *should* have a program. They need an actual published reporting channel.
- En HackerOne-side er ikke nok alene. HackerOne har også katalogsider som virksomheten ikke har tatt i bruk. Slike sider mangler vilkår og skal ha `status: unknown`.
  A HackerOne page is not enough on its own. HackerOne also hosts directory pages that the organization never claimed. Those pages have no terms and need `status: unknown`.

## Kilder og status / Sources and status

Oppgi minst én offentlig kilde i `program_url`, `security_txt` eller `source` for hver navngitte oppføring. Bruk helst virksomhetens egen policy. Sjekk at kilden støtter opplysninger om merkevare, dusør og lanseringsdato. Bruk `status: unknown` hvis rapporteringskanalen er usikker. Utelat identifiserende opplysninger og lenker for anonyme oppføringer.

Provide at least one public reference in `program_url`, `security_txt` or `source` for every named entry. Prefer the organization’s own policy. Check that it supports the stated brand, reward and launch date. Use `status: unknown` when the reporting channel is uncertain. Omit identifying details and links from unnamed entries.

Skriv merknader på norsk først. Du kan legge til en engelsk oversettelse etter ` / `. Tabellen viser bare den norske delen.

Write notes in Norwegian first. An optional English translation can follow ` / `. The README table displays only the Norwegian part.

Skriv kort og konkret, og bruk punktum eller komma i stedet for tankestrek. Sjekken avviser lange tankestreker.

Keep notes short and specific, and use a period or comma instead of a dash. The check rejects en and em dashes.

## Forhåndsvise lokalt / Preview locally

```sh
python3 -m pip install pyyaml
python3 -m unittest discover -s tests
python3 scripts/render.py
```

Kjør `python3 scripts/render.py --check` for å se om `README.md` er i sync med `programs.yaml` uten å skrive noe.

Run `python3 scripts/render.py --check` to see whether `README.md` is in sync with `programs.yaml` without writing anything.

`python3 scripts/check_links.py` sjekker at alle lenker i `programs.yaml` fungerer, om `security.txt`-filer er utløpt og om HackerOne-sider er satt på pause eller ikke er i bruk. Den kjører også automatisk hver uke.

`python3 scripts/check_links.py` checks that every link in `programs.yaml` works, whether `security.txt` files have expired and whether HackerOne pages are paused or unclaimed. It also runs automatically every week.

`python3 scripts/discover.py` leter etter norske virksomheter som ikke står i listen ennå: den henter de største selskapene og hele offentlig sektor fra Enhetsregisteret, sjekker nettsidene deres for `security.txt`, og sammenligner med disclose.io sin liste. Resultatet er kandidater som må sjekkes manuelt, ikke ferdige oppføringer. Den kjører automatisk hver måned, og rapporten ligger som artefakt på kjøringen under Actions.

`python3 scripts/discover.py` looks for Norwegian organisations not yet in the list: it pulls the largest companies and the whole public sector from Enhetsregisteret, checks their websites for a `security.txt`, and compares against disclose.io's list. The output is leads to verify by hand, not finished entries. It runs automatically every month, and the report is attached as an artifact to the run under Actions.

## Lisens / License

Ved å bidra godtar du at bidraget ditt publiseres under [CC BY 4.0](LICENSE). Alle som gjenbruker listen må kreditere kilden.

By contributing you agree that your contribution is published under [CC BY 4.0](LICENSE). Anyone reusing the list must credit the source.
