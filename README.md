# A simple reproducer for ApprovalTests.Python #251

See: https://github.com/approvals/ApprovalTests.Python/issues/251

Steps to reproduce:

1. Create an empty Python project (say, with `poetry`)
2. Add `approvaltests-minimal` dependency with version `17.2.1` or newer.
3. Try to run `pytest` (just like `poetry run pytest`). It's not even required to create any real test, TBH.

Results:

* For version `17.2.0` or older, tests are executed correctly;
* For version `17.2.1` or newer, the following error appears:

```
...
  File ".venv/lib/python3.12/site-packages/approvaltests/file_approver.py", line 8, in <module>
      from approval_utilities.utilities.multiline_string_utils import remove_indentation_from
      ModuleNotFoundError: No module named 'approval_utilities.utilities.multiline_string_utils'

```

**UPD**: Issue has been fixed in `approvaltests-minimal==18.0.0`.
