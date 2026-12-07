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

the module has only standard-library dependencies. flask dependencies come from the existing requirements file. local linux checks passed 54 module tests and 23 server tests. real remote run links and screenshots will be added after the first push has completed; no remote result is claimed in this initial report.

## preparation

the introductory github actions material linked in the assignment was consulted. this workflow performs continuous integration (automatic tests); no application deployment is configured.

## review status

lab 4 is submitted separately from `test_458391` to the shared main branch. the lab 5 branch includes the same tested code via a local fast-forward; no pull request was merged or closed.
