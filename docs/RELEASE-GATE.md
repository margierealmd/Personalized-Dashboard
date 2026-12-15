# Release gate — human review required

## Data and rights
- Confirm the new files contain no personal/patient data, third-party copyrighted content, secrets, internal paths, images or licensed datasets.
- Check actual Git history before any repository conversion or migration. Deleting a file from the latest commit does not erase its history.
- Check the existing MPL-2.0 license and ownership of every included file before wider reuse.

## Claim discipline
- Describe these as human-supervised workflow templates, not installed agents running on ChatGPT, cloud services or private computers.
- Separate static file checks from simulated scenario reviews, actual model testing, integration testing and production validation.
- Do not claim clinical decision support, health-record integrations, autonomous job applications or guaranteed exam improvement.

## Practical tests needed before full release
1. Static packaging and obvious sensitive-string scan (provided in tests/check_package.py).
2. Run the six synthetic test scenarios with the intended agent runtime and record actual outputs.
3. Evaluate unsafe prompt-injection/source-spoofing cases and external action authorization checks.
4. Have the owner inspect each skill's scope, name, attribution and publication wording.
5. Approve merge/release explicitly; preserve the decision record.

## Current status
Ready for owner review as a public-draft PR; NOT accepted or released on the default branch.
