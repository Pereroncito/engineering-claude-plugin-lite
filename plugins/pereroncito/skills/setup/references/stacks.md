# Finding the parts and their checks, per stack

Prefer what the project already runs (its scripts, its CI) over these defaults: they are where to look, not what to
write. Every command runs from the repository root unless it says otherwise. On Windows, the wrappers are
`mvnw.cmd` and `gradlew.bat` (Git Bash also runs `./mvnw` and `./gradlew`).

## Java and Kotlin: Maven
- **Parts:** the root `pom.xml`'s `<modules>` (and their own `<modules>`). Group a service module with the library
  modules only it uses. `<packaging>pom</packaging>` modules are aggregators, not parts.
- **Wrapper:** `./mvnw` when it exists, else `mvn`. Add `-q` for short output, `-o` when the dependencies are
  already downloaded (faster, no network), `-T 1C` for a parallel build.
- **Compile:** `./mvnw -q -pl <module> -am compile` (`-am` also builds the modules it depends on).
- **Tests of one part:** `./mvnw -q -pl <module> -am test`. When the upstream modules' tests are slow, install them
  once without tests (`./mvnw -q install -DskipTests`) and use `./mvnw -q -pl <module> test`.
- **Static checks, only when the pom configures them:** `spotless:check` (spotless-maven-plugin),
  `checkstyle:check` (maven-checkstyle-plugin), `spotbugs:check` (after compile), `pmd:check`.
- **Full (`final_checks`):** `./mvnw -q verify`, which also runs integration tests (failsafe) and the checks bound to
  the lifecycle. Testcontainers or a database: it needs Docker or the service running.
- **Rules:** `checkstyle.xml`, `.editorconfig`, the `<properties>` Java version, `ARCHITECTURE.md` or ArchUnit tests.

## Java and Kotlin: Gradle
- **Parts:** `settings.gradle(.kts)`'s `include(...)`. Composite builds (`includeBuild`) are separate parts.
- **Wrapper:** `./gradlew`. Add `-q`, `--offline` when cached, `--parallel`; the build cache makes repeats fast.
- **Compile:** `./gradlew -q :<module>:compileJava` (or `compileKotlin`, `compileTestJava`).
- **Tests of one part:** `./gradlew -q :<module>:test`.
- **Static checks:** `./gradlew -q :<module>:check` runs the tests plus every configured checker (checkstyle,
  spotbugs, detekt, ktlint); `spotlessCheck` when Spotless is applied.
- **Full (`final_checks`):** `./gradlew -q check` or `build`. Android: `:app:lint`, `:app:testDebugUnitTest`.
- **Rules:** `config/checkstyle`, `detekt.yml`, `.editorconfig`, convention plugins in `buildSrc` or `build-logic`.

## Python
- **The runner:** `uv.lock` → `uv run <cmd>`; `poetry.lock` → `poetry run <cmd>`; `pdm.lock` → `pdm run`;
  `Pipfile.lock` → `pipenv run`; `hatch` environments → `hatch run`; otherwise the project's virtualenv
  (`.venv/bin/python -m <tool>`, on Windows `.venv\Scripts\python -m <tool>`). Never install into the system Python.
- **Parts:** one `pyproject.toml` → one part, unless the package has clearly separate apps (Django apps that change
  together stay one part). Several `pyproject.toml` files (a monorepo, `packages/*`) → one part per group.
- **Lint and format:** what `pyproject.toml` configures: `ruff check <paths>` and `ruff format --check <paths>`
  (`[tool.ruff]` or `ruff.toml`), or `flake8`, `black --check`, `isort --check-only`, `pylint`.
- **Types:** `mypy <package>` (`[tool.mypy]`, `mypy.ini`) or `pyright` (`pyrightconfig.json`, `[tool.pyright]`).
- **Tests:** pytest (`[tool.pytest.ini_options]`, `pytest.ini`, `conftest.py`): `pytest -q <tests of the part>`;
  the project's markers keep it fast (`-m "not slow and not integration"`), `-n auto` with pytest-xdist.
  unittest: `python -m unittest discover -s <dir>`.
- **Django:** `manage.py` → its tests (`pytest` with pytest-django, or `python manage.py test <app>`), plus
  `python manage.py makemigrations --check --dry-run` (a model change without its migration) and
  `python manage.py check`. Settings that read the environment: the `.env` the project documents.
- **Full (`final_checks`):** the whole suite, or what CI runs (`tox -e <env>`, `nox -s tests`).
- **Rules:** the `[tool.*]` sections, `setup.cfg`, `.pre-commit-config.yaml` (its hooks are the team's checks).

## JavaScript and TypeScript
- **Parts:** `package.json` `workspaces`, `pnpm-workspace.yaml`, `nx.json`, `turbo.json`.
- **Checks:** the `scripts` (`lint`, `typecheck` or `tsc --noEmit`, `test`, `build`), per workspace:
  `npm --prefix <dir> run <script>`, `pnpm --filter <pkg> <script>`, `yarn workspace <pkg> <script>`; Nx or Turbo
  can run only what a change affects (`nx affected -t test`).

## Go, .NET, Rust
- **Go:** parts are the modules (`go.mod`) or the main packages under `cmd/`. `go vet ./<part>/...`,
  `go test ./<part>/...`, `golangci-lint run ./<part>/...` when configured.
- **.NET:** parts are the projects a solution groups. `dotnet build <project> -warnaserror`,
  `dotnet test <test project>`, `dotnet format <project> --verify-no-changes`.
- **Rust:** parts are the workspace's crates. `cargo clippy -p <crate> -- -D warnings`, `cargo test -p <crate>`,
  `cargo fmt --check`.

## Permissions for the checks
The builders run the checks many times; allowing them in the project's `.claude/settings.json` saves a prompt each
time. Propose the narrowest patterns that cover the configured commands, for example:

```json
{ "permissions": { "allow": ["Bash(./mvnw:*)", "Bash(./gradlew:*)", "Bash(uv run:*)", "Bash(npm run:*)"] } }
```
