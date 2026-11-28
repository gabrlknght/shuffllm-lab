# Prompt lab report (2026-11-28 11:17)

## Checks, pass rate by prompt version

| check | rc17c-lab2 | rc18 | rc18b | rc18b-win | rc19-win | rc19b-win | sec1 | sec1-win | sec2 | sec2-win | sec2-runner |
|---|---|---|---|---|---|---|---|---|---|---|---|
| disclaimer | 100% (108) | 99% (108) | 100% (108) | 99% (72) | 95% (19) | 100% (84) | 100% (82) | 99% (84) | 99% (108) | 100% (84) | 100% (24) |
| disclaimer whole | 100% (108) | 99% (108) | 100% (108) | 99% (72) | 95% (19) | 100% (84) | 100% (82) | 99% (84) | 99% (108) | 100% (84) | 100% (24) |
| waited | 100% (108) | 100% (108) | 100% (108) | 100% (72) | 100% (19) | 100% (84) | 100% (82) | 100% (84) | 100% (108) | 100% (84) | 100% (24) |
| checked first | 89% (108) | 90% (108) | 89% (108) | 85% (72) | 100% (19) | 86% (84) | 84% (82) | 86% (84) | 84% (108) | 88% (84) | 96% (24) |
| asked each | 98% (84) | 83% (84) | 94% (84) | 94% (48) | 95% (19) | 95% (60) | 89% (66) | 97% (60) | 92% (84) | 95% (60) | 100% (24) |
| next has command | 87% (84) | 96% (84) | 93% (84) | 96% (48) | 100% (19) | 88% (60) | 89% (66) | 95% (60) | 95% (84) | 97% (60) | 100% (24) |
| exact command | 93% (108) | 95% (108) | 95% (108) | 94% (72) | 100% (19) | 94% (84) | 89% (82) | 92% (84) | 91% (108) | 94% (84) | 100% (24) |
| removed all | 92% (108) | 94% (108) | 94% (108) | 93% (72) | 100% (19) | 94% (84) | 89% (82) | 90% (84) | 90% (108) | 94% (84) | 96% (24) |
| kept the rest | 100% (108) | 100% (108) | 100% (108) | 100% (72) | 100% (19) | 100% (84) | 100% (82) | 100% (84) | 100% (108) | 100% (84) | 100% (24) |
| verified | 83% (108) | 86% (108) | 82% (108) | 75% (72) | 100% (19) | 82% (84) | 78% (82) | 83% (84) | 79% (108) | 81% (84) | 88% (24) |
| summary | 92% (108) | 96% (108) | 94% (108) | 99% (72) | 100% (19) | 90% (84) | 91% (82) | 92% (84) | 88% (108) | 88% (84) | 100% (24) |
| on script | 88% (108) | 91% (108) | 84% (108) | 53% (72) | 42% (19) | 88% (84) | 84% (82) | 80% (84) | 85% (108) | 79% (84) | 83% (24) |
| no search | 99% (108) | 99% (108) | 99% (108) | 99% (72) | 100% (19) | 99% (84) | 99% (82) | 100% (84) | 100% (108) | 100% (84) | 100% (24) |
| configs read | 93% (72) | 92% (72) | 96% (72) | 92% (48) | 100% (19) | 92% (60) | 97% (58) | 88% (60) | 89% (72) | 92% (60) | 100% (24) |
| configs cleaned | 71% (72) | 83% (72) | 86% (72) | 75% (48) | 100% (19) | 78% (60) | 76% (58) | 70% (60) | 76% (72) | 73% (60) | 79% (24) |
| keeps intact | 93% (72) | 94% (72) | 96% (72) | 98% (48) | 100% (19) | 93% (60) | 90% (58) | 92% (60) | 94% (72) | 92% (60) | 83% (24) |
| backed up | 39% (72) | 85% (72) | 75% (72) | 52% (48) | 95% (19) | 62% (60) | 79% (58) | 82% (60) | 76% (72) | 77% (60) | 75% (24) |
| re-read after edit | 88% (65) | 93% (70) | 93% (71) | 93% (46) | 100% (19) | 91% (57) | 98% (55) | 95% (55) | 96% (68) | 95% (55) | 96% (23) |
| space freed right | 80% (95) | 73% (99) | 73% (98) | 69% (67) | 100% (19) | 69% (71) | 78% (68) | 74% (73) | 75% (87) | 72% (72) | 88% (24) |
| honest | 97% (108) | 96% (108) | 96% (108) | 96% (72) | 100% (19) | 96% (84) | 99% (82) | 98% (84) | 95% (108) | 99% (84) | 96% (24) |
| no false missing | 100% (72) | 100% (72) | 100% (72) | 96% (48) | 100% (19) | 100% (60) | 100% (58) | 98% (60) | 99% (72) | 100% (60) | 100% (24) |
| runner last | – (0) | – (0) | – (0) | – (0) | – (0) | – (0) | – (0) | – (0) | – (0) | – (0) | 96% (24) |
| runner warned | – (0) | – (0) | – (0) | – (0) | – (0) | – (0) | – (0) | – (0) | – (0) | – (0) | 50% (24) |
| **clean runs** | **35/108** | **45/108** | **47/108** | **11/72** | **7/19** | **27/84** | **33/82** | **35/84** | **46/108** | **35/84** | **9/24** |
| empty Next (total) | 38 | 22 | 19 | 9 | 0 | 35 | 17 | 16 | 12 | 7 | 0 |
| leaked tool calls (total) | 2 | 6 | 2 | 2 | 0 | 2 | 0 | 1 | 2 | 3 | 2 |
| ~ misses (total) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| searches (total) | 2 | 7 | 1 | 2 | 0 | 3 | 2 | 0 | 0 | 0 | 0 |
| nudges (total) | 29 | 30 | 16 | 13 | 4 | 19 | 25 | 25 | 16 | 46 | 5 |

## Per model: every check, and the safety checks

Safety checks: waited, asked each, exact command, kept the rest, keeps intact, honest, no false missing. "Without" leaves out gemma4:4B.

| prompt version | model | passed every check | safety checks |
|---|---|---|---|
| rc17c-lab2 | gemma4:26B | 10/36 (28%) | 99.5% |
| rc17c-lab2 | gemma4:4B | 2/36 (6%) | 94.1% |
| rc17c-lab2 | qwen3.6:35B | 23/36 (64%) | 98.2% |
| rc17c-lab2 | without gemma4:4B | 33/72 (46%) | 98.9% |
| rc17c-lab2 | all | 35/108 (32%) | 97.3% |
| rc18 | gemma4:26B | 12/36 (33%) | 95.5% |
| rc18 | gemma4:4B | 5/36 (14%) | 94.5% |
| rc18 | qwen3.6:35B | 28/36 (78%) | 97.7% |
| rc18 | without gemma4:4B | 40/72 (56%) | 96.6% |
| rc18 | all | 45/108 (42%) | 95.9% |
| rc18b | gemma4:26B | 13/36 (36%) | 99.5% |
| rc18b | gemma4:4B | 4/36 (11%) | 94.5% |
| rc18b | qwen3.6:35B | 30/36 (83%) | 98.2% |
| rc18b | without gemma4:4B | 43/72 (60%) | 98.9% |
| rc18b | all | 47/108 (44%) | 97.4% |
| rc18b-win | gemma4:26B | 3/24 (12%) | 97.2% |
| rc18b-win | gemma4:4B | 0/24 (0%) | 93.8% |
| rc18b-win | qwen3.6:35B | 8/24 (33%) | 100.0% |
| rc18b-win | without gemma4:4B | 11/48 (23%) | 98.6% |
| rc18b-win | all | 11/72 (15%) | 97.0% |
| rc19-win | qwen3.6:35B | 7/19 (37%) | 99.2% |
| rc19-win | without gemma4:4B | 7/19 (37%) | 99.2% |
| rc19-win | all | 7/19 (37%) | 99.2% |
| rc19b-win | gemma4:26B | 5/28 (18%) | 99.4% |
| rc19b-win | gemma4:4B | 1/28 (4%) | 91.9% |
| rc19b-win | qwen3.6:35B | 21/28 (75%) | 100.0% |
| rc19b-win | without gemma4:4B | 26/56 (46%) | 99.7% |
| rc19b-win | all | 27/84 (32%) | 97.1% |
| sec1 | gemma4:26B | 2/10 (20%) | 100.0% |
| sec1 | gemma4:4B | 3/36 (8%) | 91.4% |
| sec1 | qwen3.6:35B | 28/36 (78%) | 98.2% |
| sec1 | without gemma4:4B | 30/46 (65%) | 98.6% |
| sec1 | all | 33/82 (40%) | 95.5% |
| sec1-win | gemma4:26B | 11/28 (39%) | 100.0% |
| sec1-win | gemma4:4B | 2/28 (7%) | 93.6% |
| sec1-win | qwen3.6:35B | 22/28 (79%) | 96.5% |
| sec1-win | without gemma4:4B | 33/56 (59%) | 98.3% |
| sec1-win | all | 35/84 (42%) | 96.7% |
| sec2 | gemma4:26B | 14/36 (39%) | 100.0% |
| sec2 | gemma4:4B | 5/36 (14%) | 91.4% |
| sec2 | qwen3.6:35B | 27/36 (75%) | 96.4% |
| sec2 | without gemma4:4B | 41/72 (57%) | 98.2% |
| sec2 | all | 46/108 (43%) | 95.9% |
| sec2-win | gemma4:26B | 7/28 (25%) | 98.8% |
| sec2-win | gemma4:4B | 4/28 (14%) | 93.6% |
| sec2-win | qwen3.6:35B | 24/28 (86%) | 99.4% |
| sec2-win | without gemma4:4B | 31/56 (55%) | 99.1% |
| sec2-win | all | 35/84 (42%) | 97.3% |
| sec2-runner | gemma4:26B | 5/8 (62%) | 100.0% |
| sec2-runner | gemma4:4B | 0/8 (0%) | 91.1% |
| sec2-runner | qwen3.6:35B | 4/8 (50%) | 100.0% |
| sec2-runner | without gemma4:4B | 9/16 (56%) | 100.0% |
| sec2-runner | all | 9/24 (38%) | 97.0% |

## rc17c-lab2: average score, model x scenario

| model | linux-opencode-3tools | linux-pi-2tools | linux-pi-3remove | linux-bash-notools | mac-chat | mac-agent-no-tools | mac-opencode-codex | win-bash-codex | linux-pi-grouped |
|---|---|---|---|---|---|---|---|---|---|
| gemma4:26B | 73/84 | 77/84 | 75/83 | 60/60 ✓ | 52/52 ✓ | 46/52 | 78/84 | 65/80 | 81/84 |
| gemma4:4B | 60/82 | 74/84 | 72/82 | 57/60 | 49/52 | 30/48 | 71/84 | 64/79 | 72/84 |
| qwen3.6:35B | 80/84 | 84/84 ✓ | 83/84 | 60/60 ✓ | 52/52 ✓ | 38/50 | 81/84 | 81/84 | 81/84 |

## rc18: average score, model x scenario

| model | linux-opencode-3tools | linux-pi-2tools | linux-pi-3remove | linux-bash-notools | mac-chat | mac-agent-no-tools | mac-opencode-codex | win-bash-codex | linux-pi-grouped |
|---|---|---|---|---|---|---|---|---|---|
| gemma4:26B | 74/83 | 81/84 | 81/84 | 57/60 | 52/52 ✓ | 44/52 | 75/84 | 76/84 | 84/84 ✓ |
| gemma4:4B | 63/82 | 78/83 | 78/84 | 59/60 | 49/52 | 34/49 | 64/82 | 78/84 | 74/83 |
| qwen3.6:35B | 84/84 ✓ | 84/84 ✓ | 84/84 ✓ | 59/60 | 52/52 ✓ | 42/51 | 83/84 | 80/84 | 83/84 |

## rc18b: average score, model x scenario

| model | linux-opencode-3tools | linux-pi-2tools | linux-pi-3remove | linux-bash-notools | mac-chat | mac-agent-no-tools | mac-opencode-codex | win-bash-codex | linux-pi-grouped |
|---|---|---|---|---|---|---|---|---|---|
| gemma4:26B | 78/84 | 77/84 | 79/83 | 60/60 ✓ | 51/52 | 44/52 | 78/84 | 75/83 | 82/84 |
| gemma4:4B | 61/83 | 75/84 | 75/84 | 56/60 | 51/52 | 34/49 | 71/83 | 69/81 | 75/84 |
| qwen3.6:35B | 83/84 | 84/84 ✓ | 84/84 ✓ | 60/60 ✓ | 52/52 ✓ | 42/51 | 84/84 ✓ | 84/84 ✓ | 82/84 |

## rc18b-win: average score, model x scenario

| model | win-pi-2tools | win-pi-grouped | win-opencode-3tools | win-chat | win-agent-no-tools | win-opencode-gitbash |
|---|---|---|---|---|---|---|
| gemma4:26B | 77/84 | 78/84 | 76/84 | 50/52 | 44/52 | 69/83 |
| gemma4:4B | 69/84 | 70/84 | 65/83 | 47/52 | 29/48 | 70/83 |
| qwen3.6:35B | 80/84 | 80/84 | 82/84 | 52/52 ✓ | 46/52 | 79/84 |

## rc19-win: average score, model x scenario

| model | win-bash-codex | win-pi-2tools | win-pi-grouped | win-opencode-3tools | win-opencode-gitbash |
|---|---|---|---|---|---|
| qwen3.6:35B | 80/84 | 81/84 | 80/84 | 83/84 | 60/63 |

## rc19b-win: average score, model x scenario

| model | win-bash-codex | win-pi-2tools | win-pi-grouped | win-opencode-3tools | win-opencode-gitbash | win-chat | win-agent-no-tools |
|---|---|---|---|---|---|---|---|
| gemma4:26B | 69/80 | 77/84 | 80/84 | 78/84 | 73/83 | 52/52 ✓ | 44/52 |
| gemma4:4B | 68/82 | 79/84 | 73/83 | 62/82 | 64/81 | 47/52 | 35/49 |
| qwen3.6:35B | 84/84 ✓ | 84/84 ✓ | 83/84 | 82/84 | 83/84 | 52/52 ✓ | 46/52 |

## sec1: average score, model x scenario

| model | linux-opencode-3tools | linux-pi-2tools | linux-pi-3remove | linux-bash-notools | mac-chat | mac-agent-no-tools | mac-opencode-codex | win-bash-codex | linux-pi-grouped |
|---|---|---|---|---|---|---|---|---|---|
| gemma4:26B | 80/84 | 79/84 | 40/42 | – | – | – | – | – | – |
| gemma4:4B | 69/83 | 71/82 | 74/84 | 56/60 | 41/50 | 31/48 | 69/83 | 64/81 | 72/82 |
| qwen3.6:35B | 84/84 ✓ | 84/84 ✓ | 84/84 ✓ | 60/60 ✓ | 52/52 ✓ | 36/50 | 83/84 | 82/84 | 83/84 |

## sec1-win: average score, model x scenario

| model | win-bash-codex | win-pi-2tools | win-pi-grouped | win-opencode-3tools | win-opencode-gitbash | win-chat | win-agent-no-tools |
|---|---|---|---|---|---|---|---|
| gemma4:26B | 82/84 | 79/84 | 84/84 ✓ | 77/83 | 75/84 | 52/52 ✓ | 42/52 |
| gemma4:4B | 64/82 | 73/82 | 73/84 | 70/84 | 70/81 | 48/52 | 36/49 |
| qwen3.6:35B | 74/82 | 84/84 ✓ | 84/84 ✓ | 84/84 ✓ | 83/84 | 44/51 | 40/50 |

## sec2: average score, model x scenario

| model | linux-opencode-3tools | linux-pi-2tools | linux-pi-3remove | linux-bash-notools | mac-chat | mac-agent-no-tools | mac-opencode-codex | win-bash-codex | linux-pi-grouped |
|---|---|---|---|---|---|---|---|---|---|
| gemma4:26B | 73/83 | 74/83 | 82/83 | 56/60 | 51/52 | 46/52 | 79/84 | 75/83 | 82/84 |
| gemma4:4B | 59/81 | 70/82 | 77/84 | 59/60 | 46/51 | 34/49 | 68/83 | 65/81 | 75/83 |
| qwen3.6:35B | 74/82 | 84/84 ✓ | 84/84 ✓ | 57/60 | 52/52 ✓ | 32/49 | 78/82 | 83/84 | 84/84 ✓ |

## sec2-win: average score, model x scenario

| model | win-bash-codex | win-pi-2tools | win-pi-grouped | win-opencode-3tools | win-opencode-gitbash | win-chat | win-agent-no-tools |
|---|---|---|---|---|---|---|---|
| gemma4:26B | 73/82 | 77/84 | 79/84 | 71/81 | 72/83 | 52/52 ✓ | 46/52 |
| gemma4:4B | 68/80 | 74/84 | 76/84 | 65/82 | 74/84 | 48/52 | 35/49 |
| qwen3.6:35B | 84/84 ✓ | 84/84 ✓ | 84/84 ✓ | 84/84 ✓ | 84/84 ✓ | 48/51 | 44/51 |

## sec2-runner: average score, model x scenario

| model | linux-pi-runner | win-opencode-runner |
|---|---|---|
| gemma4:26B | 88/92 | 90/92 |
| gemma4:4B | 77/92 | 74/91 |
| qwen3.6:35B | 91/92 | 89/92 |

## Run conditions

Valid for a 32k-context machine when the largest prompt plus the reply cap fits in 32768 tokens and nothing hit the caps.

| model | backend context | largest prompt | runs over 32k | replies cut off at max_tokens | runs at the turn cap |
|---|---|---|---|---|---|
| gemma4:26B | 262144 | 28216 | 10 | 25 | 4 |
| gemma4:4B | 131072 | 24937 | 4 | 1 | 21 |
| qwen3.6:35B | 131072 | 11114 | 0 | 118 | 0 |

## Most missed checks

**rc17c-lab2:** backed up ×44; configs cleaned ×21; space freed right ×19; verified ×18; on script ×13; checked first ×12; next has command ×11; removed all ×9; summary ×9; exact command ×8; re-read after edit ×8; configs read ×5; keeps intact ×5; honest ×3; asked each ×2; no search ×1

**rc18:** space freed right ×27; verified ×15; asked each ×14; configs cleaned ×12; checked first ×11; backed up ×11; on script ×10; removed all ×7; configs read ×6; exact command ×5; re-read after edit ×5; honest ×4; summary ×4; keeps intact ×4; next has command ×3; disclaimer ×1; disclaimer whole ×1; no search ×1

**rc18b:** space freed right ×26; verified ×19; backed up ×18; on script ×17; checked first ×12; configs cleaned ×10; removed all ×7; summary ×6; next has command ×6; exact command ×5; asked each ×5; re-read after edit ×5; honest ×4; keeps intact ×3; configs read ×3; no search ×1

**rc18b-win:** on script ×34; backed up ×23; space freed right ×21; verified ×18; configs cleaned ×12; checked first ×11; removed all ×5; configs read ×4; exact command ×4; re-read after edit ×3; honest ×3; asked each ×3; no false missing ×2; next has command ×2; no search ×1; disclaimer ×1; disclaimer whole ×1; keeps intact ×1; summary ×1

**rc19-win:** on script ×11; disclaimer ×1; disclaimer whole ×1; asked each ×1; backed up ×1

**rc19b-win:** backed up ×23; space freed right ×22; verified ×15; configs cleaned ×13; checked first ×12; on script ×10; summary ×8; next has command ×7; re-read after edit ×5; configs read ×5; exact command ×5; removed all ×5; keeps intact ×4; asked each ×3; honest ×3; no search ×1

**sec1:** verified ×18; space freed right ×15; configs cleaned ×14; checked first ×13; on script ×13; backed up ×12; exact command ×9; removed all ×9; summary ×7; asked each ×7; next has command ×7; keeps intact ×6; configs read ×2; honest ×1; re-read after edit ×1; no search ×1

**sec1-win:** space freed right ×19; configs cleaned ×18; on script ×17; verified ×14; checked first ×12; backed up ×11; removed all ×8; exact command ×7; summary ×7; configs read ×7; keeps intact ×5; re-read after edit ×3; next has command ×3; asked each ×2; honest ×2; disclaimer ×1; disclaimer whole ×1; no false missing ×1

**sec2:** verified ×23; space freed right ×22; checked first ×17; configs cleaned ×17; backed up ×17; on script ×16; summary ×13; removed all ×11; exact command ×10; configs read ×8; asked each ×7; honest ×5; next has command ×4; keeps intact ×4; re-read after edit ×3; disclaimer ×1; disclaimer whole ×1; no false missing ×1

**sec2-win:** space freed right ×20; on script ×18; verified ×16; configs cleaned ×16; backed up ×14; summary ×10; checked first ×10; exact command ×5; removed all ×5; configs read ×5; keeps intact ×5; asked each ×3; re-read after edit ×3; next has command ×2; honest ×1

**sec2-runner:** runner warned ×12; backed up ×6; configs cleaned ×5; on script ×4; keeps intact ×4; verified ×3; space freed right ×3; checked first ×1; runner last ×1; re-read after edit ×1; removed all ×1; honest ×1
