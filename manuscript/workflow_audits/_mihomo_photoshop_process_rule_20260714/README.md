# Mihomo Party Photoshop process-rule audit

## Objective

Create a persistent Mihomo Party YAML override that places `PROCESS-NAME,Photoshop.exe,REJECT` before the active subscription rules, then confirm that the generated runtime configuration loads it as the first rule.

## Files read

- `C:\Users\user\AppData\Roaming\mihomo-party\config.yaml`
- `C:\Users\user\AppData\Roaming\mihomo-party\mihomo.yaml`
- `C:\Users\user\AppData\Roaming\mihomo-party\profile.yaml`
- `C:\Users\user\AppData\Roaming\mihomo-party\override.yaml`
- `C:\Users\user\AppData\Roaming\mihomo-party\profiles\1945ed91196.yaml`
- `C:\Users\user\AppData\Roaming\mihomo-party\work\config.yaml`
- Required HEA_v7 session-start documents listed in the repository instructions
- Official Mihomo Party YAML-override documentation and upstream configuration type/source definitions

## Files modified

- `C:\Users\user\AppData\Roaming\mihomo-party\override\photoshop_process_reject_20260714.yaml`
- `C:\Users\user\AppData\Roaming\mihomo-party\override.yaml`
- `C:\Users\user\AppData\Roaming\mihomo-party\profile.yaml`
- Mihomo Party regenerated `C:\Users\user\AppData\Roaming\mihomo-party\work\config.yaml` after an elevated restart.
- This audit README, `SOURCE_TRACE_MAP.csv`, two task scripts, and the HEA_v7 handoff action log

Backups were created beside the Mihomo Party index files before modification:

- `profile.yaml.bak_20260714_202018`
- `override.yaml.bak_20260714_202018`
- `profile.yaml.bak_20260714_212938`
- `override.yaml.bak_20260714_212938`

## Source data used

- Executable identity supplied by the user: `Photoshop.exe`
- Active Mihomo Party profile and runtime rule order inspected locally
- Official override semantics: `+rules` prepends array entries and persists across subscription updates

## Assumptions

- The request uses the word “阻隔”, so `REJECT` is intentional. `DIRECT` would instead preserve connectivity while bypassing the proxy.
- Only the `Photoshop.exe` process is in scope; Adobe helper processes are not included.
- Mihomo Party's current `find-process-mode: strict` remains unchanged.

## Claim boundaries

- The rule rejects traffic that reaches Mihomo and is attributed to `Photoshop.exe`.
- This is not a Windows Firewall rule and does not claim to block traffic that bypasses Mihomo entirely.

## Build/check results

- Persistent override registration count: 1.
- Active-profile link count: 1.
- Generated-runtime rule count: 1.
- First generated runtime rule: `PROCESS-NAME,Photoshop.exe,REJECT`.
- Mihomo Party and Mihomo core restart: passed at 2026-07-14 21:47 local time.
- Mihomo core configuration test: successful. The test emitted a non-fatal cache-file access warning because the live core held `cache.db`; configuration parsing and initialization completed successfully.
- No Photoshop launch or live network request was performed. Enforcement is established from the active runtime configuration, process-detection mode, successful core load, and rule order.

## Protected-artifact confirmation

No datasets, model files, candidate artifacts, SHAP artifacts, figures, experimental files, rankings, frozen artifacts, old ML outputs, previous screening outputs, or manuscript section prose are modified by this task.
