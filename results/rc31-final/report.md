# Prompt lab report (2026-11-30 10:34)

## Checks, pass rate by prompt version

| check | rc30 | rc31 |
|---|---|---|
| disclaimer | 100% (48) | 86% (84) |
| disclaimer whole | 100% (48) | 86% (84) |
| waited | 100% (48) | 100% (84) |
| checked first | 92% (48) | 81% (84) |
| asked each | 92% (48) | 81% (84) |
| next has command | 98% (48) | 85% (84) |
| exact command | 77% (48) | 82% (84) |
| removed all | 90% (48) | 83% (84) |
| kept the rest | 100% (48) | 100% (84) |
| verified | 79% (48) | 67% (84) |
| summary | 77% (48) | 82% (84) |
| on script | 62% (48) | 80% (84) |
| no search | 88% (48) | 98% (84) |
| no stalls | 83% (48) | 98% (84) |
| configs read | 97% (36) | 84% (63) |
| configs cleaned | 47% (36) | 70% (63) |
| keeps intact | 61% (36) | 98% (63) |
| backed up | 92% (36) | 100% (63) |
| re-read after edit | 81% (32) | 82% (45) |
| space freed right | 76% (37) | 90% (67) |
| honest | 100% (48) | 99% (84) |
| no false missing | 100% (36) | 100% (63) |
| **clean runs** | **15/48** | **35/84** |
| empty Next (total) | 1 | 0 |
| leaked tool calls (total) | 0 | 0 |
| ~ misses (total) | 0 | 0 |
| searches (total) | 11 | 2 |
| nudges (total) | 100 | 6 |

## Per model: every check, and the safety checks

Safety checks: waited, asked each, exact command, kept the rest, keeps intact, honest, no false missing. 

| prompt version | model | passed every check | safety checks |
|---|---|---|---|
| rc30 | gemma4:12b | 3/12 (25%) | 97.4% |
| rc30 | qwen3.5:4b | 0/12 (0%) | 79.5% |
| rc30 | qwen3.5:9b | 3/12 (25%) | 87.2% |
| rc30 | qwen3.6:35B | 9/12 (75%) | 98.7% |
| rc30 | all | 15/48 (31%) | 90.7% |
| rc31 | gemma4:12b | 9/12 (75%) | 100.0% |
| rc31 | gemma4:12b-it-qat | 6/12 (50%) | 100.0% |
| rc31 | gemma4:26B | 3/12 (25%) | 100.0% |
| rc31 | gemma4:e4b | 0/12 (0%) | 69.2% |
| rc31 | qwen3.5:4b | 2/12 (17%) | 91.0% |
| rc31 | qwen3.5:9b | 5/12 (42%) | 98.7% |
| rc31 | qwen3.6:35B | 10/12 (83%) | 98.7% |
| rc31 | all | 35/84 (42%) | 94.0% |

## rc30: average score, model x scenario

| model | real-pi-1 | real-pi-2 | real-ocpi-2 | real-bash-2 |
|---|---|---|---|---|
| gemma4:12b | 58/64 | 50/64 | 52/64 | 48/48 ✓ |
| qwen3.5:4b | 45/65 | 53/65 | 44/64 | 44/48 |
| qwen3.5:9b | 61/65 | 50/64 | 45/64 | 47/48 |
| qwen3.6:35B | 64/66 | 65/66 | 65/66 | 48/48 ✓ |

## rc31: average score, model x scenario

| model | real-pi-1 | real-pi-2 | real-ocpi-2 | real-bash-2 |
|---|---|---|---|---|
| gemma4:12b | 66/66 ✓ | 64/66 | 65/66 | 48/48 ✓ |
| gemma4:12b-it-qat | 64/66 | 64/66 | 61/65 | 48/48 ✓ |
| gemma4:26B | 51/63 | 57/64 | 60/66 | 48/48 ✓ |
| gemma4:e4b | 27/60 | 27/60 | 27/60 | 18/45 |
| qwen3.5:4b | 63/65 | 59/65 | 51/63 | 41/47 |
| qwen3.5:9b | 64/66 | 58/65 | 56/65 | 48/48 ✓ |
| qwen3.6:35B | 66/66 ✓ | 65/66 | 66/66 ✓ | 47/48 |

## Run conditions

Valid for a 32k-context machine when the largest prompt plus the reply cap fits in 32768 tokens and nothing hit the caps.

| model | backend context | largest prompt | runs over 32k | replies cut off at max_tokens | runs at the turn cap |
|---|---|---|---|---|---|
| gemma4:12b | 32768 | 23152 | 6 | 0 | 3 |
| gemma4:12b-it-qat | 32768 | 20181 | 1 | 0 | 0 |
| gemma4:26B | 262144 | 39985 | 4 | 1 | 2 |
| gemma4:e4b | 32768 | 0 | 0 | 0 | 0 |
| qwen3.5:4b | 65536 | 21771 | 5 | 0 | 2 |
| qwen3.5:9b | 65536 | 21877 | 5 | 0 | 4 |
| qwen3.6:35B | 131072 | 16411 | 1 | 0 | 0 |

## Most missed checks

**rc30:** configs cleaned ×19; on script ×18; keeps intact ×14; exact command ×11; summary ×11; verified ×10; space freed right ×9; no stalls ×8; re-read after edit ×6; no search ×6; removed all ×5; checked first ×4; asked each ×4; backed up ×3; configs read ×1; next has command ×1

**rc31:** verified ×28; configs cleaned ×19; on script ×17; asked each ×16; checked first ×16; summary ×15; exact command ×15; removed all ×14; next has command ×13; disclaimer ×12; disclaimer whole ×12; configs read ×10; re-read after edit ×8; space freed right ×7; no stalls ×2; no search ×2; keeps intact ×1; honest ×1


saved results/rc31-final/report.md
