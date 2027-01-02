# aurora-cloudbank-symbolic#1863: deps: bump the cli-python group across 1 directory with 5 updates

- URL: <https://github.com/AUo959/aurora-cloudbank-symbolic/pull/1863>
- State at archive: open (closed after this archive lands)
- Author: dependabot[bot]
- Created: 2026-12-21T13:47:35Z
- Head: `dependabot/pip/cli/cli-python-dd18bf7725` @ `73b5843043302f9b8f8f9610e55c5309ce0c087c` (`refs/pull/1863/head` keeps the commit)
- Reason for closing: it raises `aurora-sdk` to `>=0.4.0`. CloudBank's own SDK is 0.1.0 and unpublished, and the `aurora-sdk` on PyPI is an unrelated project first released on 2026-12-17, so merging would have made the CLI depend on outside code. [CloudBank #1973](https://github.com/AUo959/aurora-cloudbank-symbolic/pull/1973) points the requirement at `sdk/python` and tells Dependabot to ignore the name.
- Not lost: the other four updates (typer, pyyaml, mypy, ruff) are ordinary version floors that Dependabot can propose again on its weekly run.

## Diff

```diff
diff --git a/cli/pyproject.toml b/cli/pyproject.toml
index 72a17331e7..db203cae0a 100644
--- a/cli/pyproject.toml
+++ b/cli/pyproject.toml
@@ -28,12 +28,12 @@ classifiers = [
 ]
 
 dependencies = [
-    "aurora-sdk>=0.1.0",
+    "aurora-sdk>=0.4.0",
     # Ceiling per the selective-bounding policy: typer is one of the three
     # dependencies #1417 identifies as having a breaking-major history.
-    "typer[all]>=0.29.3,<1.0.0",
+    "typer[all]>=0.29.5,<1.0.0",
     "rich>=15.0.0",
-    "pyyaml>=6.0.4",
+    "pyyaml>=6.0.5",
     "python-dotenv>=1.2.4",
 ]
 
@@ -41,8 +41,8 @@ dependencies = [
 dev = [
     "pytest>=9.2.0",
     "pytest-asyncio>=1.5.0",
-    "mypy>=2.4.1",
-    "ruff>=0.17.7",
+    "mypy>=2.5.0",
+    "ruff>=0.17.8",
     "black>=26.12.0",
 ]
 
```
