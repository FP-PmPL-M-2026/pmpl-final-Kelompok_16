# Testing: Langit Kita CLI

## Test Cases (Run 1)
| ID | Requirement | Input | Expected | Actual | Result |
|----|-------------|-------|----------|--------|--------|
| T1 | R1, R2, R3, R5 | "Surabaya" | Show the menu option | Show the menu option | Pass |
| T2 | R1, R2, R3, R5 | "ajshfiahjdue" (random) | koordinat lokasi tidak ditemukan | koordinat lokasi tidak ditemukan | Pass |
| T3 | R1 | 1 | Show the current weather | Show the current weather | Pass |
| T4 | R2 | 2 | Show 7-Day weather forecast | 7-Day weather forecast | Pass |
| T5 | R3 | 3 | Show the current temperature | Show the current temperature | Pass |
| T6 | R4 | 4, (C/R/F/K) | Change the temperature unit to the one selected | Change the temperature unit to the one selected | Pass |
| T7 | R4 | 4, !(C/R/F/K) | Invalid input selection | The temperature unit is set to C. | Fail |
| T8 | R5 | 5 | Show the current air quality | Show the current air quality | Pass |
| T9 | R1, R2, R3, R5 | 6 | Select another location | Select another location |
| T10 | - | 0 | Quit the program | Quit the program | Pass |
| T11 | - | !(0-6) | Invalid input selection | Invalid input selection | Pass |

## Test Cases (Run 2)

| ID | Requirement | Input | Expected | Actual | Result |
|----|-------------|-------|----------|--------|--------|
| T7 | R4 | 4, !(C/R/F/K) | Invalid input selection | Invalid input selection and the temperature unit is set to C. | Pass |
## Sumary
11 test cases:
- Run 1: 10 Pass, 1 Fail.
- Run 2: 11 Pass.
