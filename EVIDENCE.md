# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit: [dfecbe6fa71e633eecac8e66403226fa490f9dfa]
- Reused lab files, tests and examples: [calculator.py,check.sh,test_calculator.py,readme,requirements,run.sh]
- Feature branch and PR: [https://github.com/Oataconzz/Calculator/pull/2]
- Self-review: [reviewed previous commits for errors or unintentional changes,found none]

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: [R1,Batch_calc]

- Expected result and actual failure: 
    test_process_add() should return ("OK", 5.0, "") when adding "2" and "3".

- Before/fix commits: [dfecbe6fa71e633eecac8e66403226fa490f9dfa]
- Failing/passing local runs: 
    FAILED test_calculator.py::test_process_calculation - AssertionError: assert ('OK', 1003.0, '') == ('ERROR', '',...VALID_NUMBER')
- Failing/passing CI runs: 
    https://github.com/Oataconzz/Calculator/actions/runs/48447959363/job/148816472913
- CI diagnosis: 
    event
        pull request
    runner
        1s
        Current runner version: '2.338.2'
        Runner Image Provisioner
        Operating System
        Runner Image
        GITHUB_TOKEN Permissions
        Secret source: Actions
        Cache mode: write
        Prepare workflow directory
        Prepare all required actions
        Getting action download info
        Download action repository 'actions/checkout@v4' (SHA:11d5960a326750d5838078e36cf38b85af677262)
        Download action repository 'actions/setup-python@v7' (SHA:6d4fd22b20465ccc0f7354476588e8df7c9ca0e0)
        Complete job name: tests
    job
        Complete job name: tests
    failed step
        =================================== FAILURES ===================================
        _______________________________ test_process_add _______________________________

        def test_process_add():
        assert process_calculation("add", "2", "3") == ("OK", 5.0, "")
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    log message
        failing test
- Cause and implementation fix:
        the process functions had been writen incorrectly when we rewrote them the tests returned as expected

## 3. Repeatable checks and local hook

- Common check script: [path and invocation used locally and in CI]
- Prerequisites and hook installation: [commands or README reference]
- Blocked commit attempt: [short transcript, base commit and working-tree state]
- Permitted commit after the fix: [short transcript and resulting hash]
- Hook limitations and independent CI checks: [your explanation]

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs:
    command:
        python batch_runner.py data/normal.csv results.csv
        python batch_runner.py data/mixed.csv mixed-results.csv
    output:
        Processed 6 records: 6 succeeded, 0 failed
        Processed 8 records: 4 succeeded, 4 failed.
                    Record 2: DIVISION_BY_ZERO
                    Record 4: UNKNOWN_OPERATION
                    Record 5: INVALID_NUMBER
                    Record 8: INVALID_NUMBER
    
- Container build/run commands and image tag:
     Build command: docker build -t calculator-batch:1.0 
     Image tag: calculator-batch:1.0
     Normal batch: docker run --rm calculator-batch:1.0
     Mixed batch: docker run --rm -v "${PWD}:/app" calculator-batch:1.0 python batch_runner.py data/mixed.csv mixed-results-docker.csv
- Input/output transfer:
    Docker copies the input files into the container. A volume mount shares the project folder with the container so output files appear in the Windows project folder.
- Mixed-run interpretation:
    Record 2: DIVISION_BY_ZERO
    Record 4: UNKNOWN_OPERATION
    Record 5: INVALID_NUMBER
    Record 8: INVALID_NUMBER
    Processed 8 records: 4 succeeded, 4 failed.
- Python version and Docker environment:
    Host Python 3.15.2. Docker Desktop 4.102.0 with Docker Engine 29.10.1, using Linux containers through WSL2. The container image uses Python 3.11 via `python:3.11-slim`.

## 5. Container checks in CI during development

- Checked-out source commit and CI run: [hash, URL and saved file in evidence/]
- Test gate, image build and smoke-test outcomes: [steps and results]
- Smoke fixture and expected-output check: [paths and what is asserted]
- Failure handling: [why failed tests stop the build and wrong output fails CI]

## 6. Reproduction notes

- Checkout tested during development: [commit]
- Documented setup and commands tried: [README reference]
- Outcome and any limitations: [your results]

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
