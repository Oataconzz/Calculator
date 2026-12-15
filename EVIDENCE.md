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

- Common check script: ./check.sh
- Prerequisites and hook installation: readme.md

- Blocked commit attempt:
    ================================================= test session starts =================================================
        platform win32 -- Python 3.15.2, pytest-9.2.0, pluggy-1.7.0 -- C:\Users\frodo\AppData\Local\Python\pythoncore-3.15-64\python.exe
        cachedir: .pytest_cache
        rootdir: C:\Users\frodo\Documents\skoolstuff\devops\calculator
        collected 16 items

        test_calculator.py::test_add PASSED                                                                              [  6%]
        test_calculator.py::test_subtract PASSED                                                                         [ 12%]
        test_calculator.py::test_divide PASSED                                                                           [ 18%]
        test_calculator.py::test_multiply PASSED                                                                         [ 25%]
        test_calculator.py::test_divide_uneven PASSED                                                                    [ 31%]
        test_calculator.py::test_circleArea PASSED                                                                       [ 37%]
        test_calculator.py::test_process_add PASSED                                                                      [ 43%]
        test_calculator.py::test_process_subtract PASSED                                                                 [ 50%]
        test_calculator.py::test_process_multiply PASSED                                                                 [ 56%]
        test_calculator.py::test_process_divide PASSED                                                                   [ 62%]
        test_calculator.py::test_process_divide_uneven PASSED                                                            [ 68%]
        test_calculator.py::test_process_divide_by_zero PASSED                                                           [ 75%]
        test_calculator.py::test_process_unknown_operation PASSED                                                        [ 81%]
        test_calculator.py::test_process_invalid_number PASSED                                                           [ 87%]
        test_calculator.py::test_process_whitespace PASSED                                                               [ 93%]
        test_hook_failure.py::test_hook_blocks_commit FAILED                                                             [100%]

        ====================================================== FAILURES =======================================================
        _______________________________________________ test_hook_blocks_commit _______________________________________________

            def test_hook_blocks_commit():
        >       assert False
        E       assert False

        test_hook_failure.py:2: AssertionError
        =============================================== short test summary info ===============================================
        FAILED test_hook_failure.py::test_hook_blocks_commit - assert False
        ============================================ 1 failed, 15 passed in 0.13s =============================================

- Permitted commit after the fix:
    added the pre-commit quality gate test
    15 passed in 0.04s
    7e7088545a29f00c0251af1f85f46e6d9fa9f283
- Hook limitations and independent CI checks: 
    The hook can be skipped or turned off, so its not completely reliable but gitHub Actions runs its own tests to make sure the changes are still checked.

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

- Checked-out source commit and CI run: 
    https://github.com/Oataconzz/Calculator/actions/runs/49664034214/job/152970106696
    5e9a593654677f7fd7bed13513300d73ba538320

- Test gate, image build and smoke-test outcomes:
    gitHub actions installed the development requirements and ran pytest 
    docker image was built and tested locally
    normal batch = 6 records successful
    mixed batch =  8 records 4 were successful and 4 expected failures

- Smoke fixture and expected-output check:
    docker container was tested using data/normal.csv
    docker container was tested using data/normal.csv
    and data/mixed.csv
    normal file = 6 records successful
    The mixed file = 8 records  4 were successful and 4 failures 
    expected errors: DIVISION_BY_ZERO, UNKNOWN_OPERATION and INVALID_NUMBER.

- Failure handling:
    If any of the tests fail github actions marks the
    workflow as failed which stops faulty changes from
    passing the checks the container output should also be checked against the expected results so that incorrect calculations are properly caught


## 6. Reproduction notes

- Checkout tested during development: [5e9a593654677f7fd7bed13513300d73ba538320]
- Documented setup and commands tried: README.md
- Outcome and any limitations: 
    both batch files worked in python and docker
    normal: 6 successful records
    mixed: 4 successful and 4 expected failures
    docker used python 3.11 and host used python 3.15.2

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
