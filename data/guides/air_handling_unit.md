# Troubleshooting Guide: Air Handling Units (AHU)

## Safety first
- LOTO on the fan motor. Wait for the fan to stop fully, because it can freewheel.
- **Cleanroom AHUs (Grade B/C):** any intervention needs a work permit and **QA notification before you start**. Room classification may need re-validation afterwards.

## Symptom → likely cause → checks
| Symptom | Likely cause | Checks / action |
|---|---|---|
| Low airflow, filter DP high | Clogged filters | Compare DP against the limits (pre-filter 150 Pa, fine filter 250 Pa). Replace them (FLT-PRE-24, FLT-FINE-24). |
| Squealing from the fan section | Worn or loose V-belt | Check tension and wear. Replace the belt set (VB-A42). |
| Water leaking below the unit | Blocked condensate drain | Clean the drain pan and trap, and check the slope. |
| Room differential-pressure alarm | Damper actuator failure, filter loading, or a door left open | Check the damper actuator (DA-24V) and the filter DP, and confirm that the doors are closed. **In cleanrooms, inform QA immediately: product may be at risk.** |

## Priority rule
- A pressure or airflow alarm on a cleanroom AHU is always **Critical**.
