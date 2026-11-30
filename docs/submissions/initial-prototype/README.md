# Initial prototype package

Prepared on 25 November 2026 for the initial prototype deadline (27 November 2026) and handed over to be forwarded to the student.
**Whether it was submitted, and in what form, has not been confirmed in this record.**

## The exact package
- Download: the `Prototype.zip` file on the repository's [initial-prototype release](https://github.com/Stradok/glasgow-ae-early-warning/releases/tag/initial-prototype).
- SHA-256: `31d5d81237581345c2899a44a25eee3833b3f20297d89831f9cdd0afea30f98d`
- The report that went inside it is kept here: `Initial Prototype Report.docx` and `.pdf` (3 pages: what is built, how it was checked,
  limits, what is planned for the final submission). It was drafted with AI assistance, as the report itself states.

## What is in the zip
| Path | Contents |
|---|---|
| `README.md` | How to run it, what is included, limits, credits, AI assistance statement |
| `Makefile` | `setup`, `guide-demo`, `adduser`, `demo`, `test` |
| `Initial Prototype Report.docx` / `.pdf` | The report |
| `prototype/` | The tool and its 97 tests |
| `analysis/` | Only what the tool needs: `forecast_lib.py`, `build_dataset.py`, `requirements.txt`, `data/weekly_dataset.csv`, `data/raw_weather_daily.json` |

The full analysis, results, interim report, videos and ethics papers are **not** in the package.

## How it relates to this repository
On 30 November 2026 every code and data file in the package was byte-identical to the same file in this repository. Only the
package's top-level `README.md`, its `Makefile`, `.gitignore`, three references in `prototype/README.md` and the report differ.

## Checks made before it was handed over (25 November 2026)
From a clean copy: `make guide-demo` ran, `make test` gave 97 passed, an offline forecast ran and the web page answered.
`make setup` was not run from scratch on the package.
