Of the girls born in France in 1900 whose names are on file, 45% got one of the ten most popular names, and one in five was called Marie. In 2025 the top ten went to 9% of girls, and the most popular name, Louise, to about one in 90. This dataset has the first names given in France each year since 1900, with how many babies got each one and its rank.

Updated annually, in July. The latest names are for babies born in 2025.

## What stands out

- **Parents used to agree on names far more.** Half the boys on file for 1945 got a top-ten name. In 2025 it was 11%. Over the same years the number of different boys' names went from about 900 to 6,700, counting those given to three or more babies.
- **Marie and Jean led for more than half a century.** Jean was the top boys' name every year from 1900 to 1957. Marie was top for girls every year from 1900 to 1958 except 1955, when Martine passed it.
- **Some names come and go in a generation.** Nathalie went from about 2,800 girls in 1960 to 31,000 in 1966, and about 10 in 2025. Kevin, counted with Kévin, went from about 1,200 boys in 1980 to 14,000 in 1991 and 90 in 2025.
- **Others come back.** Louise went to 2.8% of the girls on file for 1900 and only 0.02% in 1970. It has been the top girls' name every year since 2022.
- **Camille has switched twice.** More boys than girls got it in 1900. From 1967 to 2021 more girls did. The two were level in 2022, and boys have led since.

## Data

- `data/top-ten-share.csv`: one row per year and sex, with the share given a top-ten name and the number of different names.
- `data/top-ten-names.csv`: the ten most popular names for girls and for boys, each year.
- `data/well-known-names.csv`: six names each year, Nathalie and Kevin among them. Only here are spellings that differ just in accents added together.
- `data/girls-names.csv` and `data/boys-names.csv`: every published name, about 393,000 and 332,000 rows. The columns are the same.

Names are in capitals, with the accents INSEE gives them.

## Caveats

- **The early years are not all births.** INSEE, the French statistics office, uses a register of people it has kept since 1946, and says names before then may be incomplete. The file has about 413,000 people born in 1900, when [some 879,000 births](https://www.insee.fr/fr/statistiques/6524906?sommaire=6524912) were declared. By 1930 it has nearly nine in ten. Compare shares, not counts, across those years.
- **Rare names are missing.** A name given only once or twice to girls, or to boys, in a year isn't listed for that sex. In 2025 the file covers about 92% of births. Every share here is of the babies in the file, so the top ten's share of all births would be a little lower.
- **Some names are later changes.** INSEE says a few names in the file were taken after birth, not given at birth.
- **Counts are rounded to the nearest 5.** A count of 5 can mean 3 to 7, and more than half the rows are 5s. INSEE ranks the names on the exact counts, and puts exact ties in random order.
- **Each spelling is its own name.** KEVIN and KÉVIN are ranked apart, and so are MARIE and MARIE-LOUISE. Only the first name counts, and a space nearly always ends it, so Marie Louise without a hyphen is a Marie.
- **Recent years can still change.** INSEE corrects the last three years with each release.
- **Only births in France count.** The overseas departments are in, Mayotte from 2012.

For the same subject across the Channel, see [Baby Names in England and Wales since 1996](https://datahub.io/core/baby-names-england-wales).

## Source and licence

Source: Insee, [Fichier des prénoms](https://www.insee.fr/fr/statistiques/8595130), national file, last updated 16 July 2026 and retrieved 23 December 2026.

Licence: free to reuse, including commercially, with credit. [INSEE's legal notice](https://www.insee.fr/fr/information/2008466) says: "Sauf mention contraire, les informations publiques diffusées sur ce site (données, bases de données, publications, fichiers téléchargeables) sont mises à disposition sous la Licence Ouverte / Open Licence version 2.0 (Etalab)." It asks for the credit "Source : Insee" and the date of the last update.

We translated the column names, split the file into girls and boys, and made the three small tables. Names, counts and ranks are as published. INSEE is not responsible for this version. DataHub's own work is offered under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/france-first-names/blob/main/.github/workflows/update.yml) looks for a new file on the 21st of July, August and September. The build stops if the columns or the rounding change, if a year is missing, or if INSEE's ranks don't match its counts. To refresh by hand, run `scripts/fetch.py` and then `scripts/build.py` (Python 3, standard library only).
