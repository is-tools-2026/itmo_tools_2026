# lab 5: coffee tests in github actions

isu: 458391. branch: `main_458391`.

## workflow

[main.yml](../.github/workflows/main.yml) runs after every push without branch filters. one job uses a matrix with `ubuntu-latest` and `windows-latest`, so both systems run independently. each runner checks out the code, sets up python 3.12, installs the server requirements, and runs all 54 module tests and 23 server tests from lab 4. utf-8 mode makes the russian output portable. fail-fast is disabled so a failure on one system does not cancel evidence from the other.

```sh
python -m pip install -r Coffee/server-coffee/requirements.txt
cd Coffee
python -m unittest -v test_coffe.py
cd server-coffee
python -m unittest -v test_server.py
```

## validation

the module has only standard-library dependencies. flask dependencies come from the existing requirements file. local linux checks passed 54 module tests and 23 server tests. the real [push run #109](https://github.com/is-tools-2026/itmo_tools_2026/actions/runs/47882807318) completed successfully for commit `4e710e547cf2ac5549f3ebcce45e3925f0f757eb` on 7 december 2026. the current actions use node 24 (`actions/checkout@v6` and `actions/setup-python@v6`).

| runner | module tests | server tests | failures / errors / skips | result |
| --- | ---: | ---: | --- | --- |
| [ubuntu-latest](https://github.com/is-tools-2026/itmo_tools_2026/actions/runs/47882807318/job/146851775469) | 54 / 54 | 23 / 23 | 0 / 0 / 0 | success |
| [windows-latest](https://github.com/is-tools-2026/itmo_tools_2026/actions/runs/47882807318/job/146851776238) | 54 / 54 | 23 / 23 | 0 / 0 / 0 | success |

the actual job logs were retrieved and checked, including both test counts and final OK results. test-step output is saved in [ubuntu log](evidence/lab5-ubuntu-tests.txt) and [windows log](evidence/lab5-windows-tests.txt).

![push run summary and both successful matrix jobs](evidence/lab5-summary.jpg)

## detailed job screenshots

screenshots were captured from the actual signed-in github actions job pages. log search highlights the two `Ran` summary lines; screenshots show their adjacent OK results and the successful runner status.

![ubuntu module: 54 tests passed](evidence/lab5-ubuntu-module.jpg)

![ubuntu server: 23 tests passed](evidence/lab5-ubuntu.jpg)

![windows module: 54 tests passed](evidence/lab5-windows-module.jpg)

![windows server: 23 tests passed](evidence/lab5-windows.jpg)

## preparation

the introductory github actions material linked in the assignment was consulted. this workflow performs continuous integration (automatic tests); no application deployment is configured.

## review status

lab 4 is submitted in [pull request #210](https://github.com/is-tools-2026/itmo_tools_2026/pull/210) from `test_458391` to the shared main branch. the lab 5 branch includes the same tested code via a local fast-forward; no pull request was merged or closed.
