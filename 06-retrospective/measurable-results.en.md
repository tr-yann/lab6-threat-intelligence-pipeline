[Lire en Français](measurable-results_fr.md) | English version

# Validation results and evidence

## Evidence status

No quantitative performance, compliance, risk-reduction, detection, or cost-saving result is claimed by this repository until the relevant exercise has been executed and its evidence has been captured. A design target or illustrative scenario must not be presented as an observed result.

| Measure | Status | Evidence required |
|---|---|---|
| Functional validation | Pending execution | Test command, dated output, test report |
| Security validation | Pending execution | Tool/version, configuration, findings, disposition |
| Operational performance | Not measured | Defined workload, repeatable method, raw observations |
| Governance/control coverage | Design mapping only | Source framework/version, applicability rationale, reviewer sign-off |

## Reproduction record

For each run, record:
- commit SHA and branch;
- date, environment and tool versions;
- exact commands and configuration;
- exit status and unedited output;
- deviations, exceptions and known limitations.

Store sanitized outputs under `evidence/`. Never commit credentials, personal data, production logs, live indicators, or unredacted sensitive infrastructure details.

## Interpretation and limitations

A successful automated check validates only the checks actually executed. It does not establish regulatory compliance, certification, audit assurance, production readiness, or effectiveness in a live environment. Framework mappings are analytical aids and require validation against the authoritative, current source texts and the organisation's actual scope.
