# Releasing

A release is a version of the whole toolkit: skills, prompts, templates, the CLI and the MCP server. Each release has a git tag such as `v1.2.0`.

The CLI reads toolkit content from the release tag that matches its own version. `ai-pm-toolkit@1.2.0` reads tag `v1.2.0`, so later changes to `main` can never break a copy someone already has. Users who want the newest content can add `--latest`.

## One-time setup

Do these once, in order.

### 1. Create an npm account

1. Sign up at [npmjs.com/signup](https://www.npmjs.com/signup) and verify your email address.
2. Turn on two-factor authentication in your account settings.

### 2. Claim the package name with a first manual publish

The package name `ai-pm-toolkit` is free until someone publishes it. Publishing the first version yourself claims it.

From an up-to-date copy of `main`:

```bash
cd cli
npm login          # opens your browser to sign in
npm ci
npm publish        # asks for your two-factor code
```

Check it worked at [npmjs.com/package/ai-pm-toolkit](https://www.npmjs.com/package/ai-pm-toolkit).

### 3. Let GitHub Actions publish future versions

1. On npmjs.com, open the `ai-pm-toolkit` package, then **Settings**.
2. Under **Trusted publishing**, add a GitHub Actions publisher:
   - Organisation or user: `nxh584`
   - Repository: `ai-pm-toolkit`
   - Workflow filename: `release-cli.yml`
   - Environment: leave blank
3. Under **Publishing access**, choose to require two-factor authentication and disallow tokens. Trusted publishing does not use a token, so nothing else is needed.

From now on, npm only accepts new versions that were built by `.github/workflows/release-cli.yml` in this repository.

### 4. Create the matching release

The first published version also needs its release tag, because that is where it reads content from. On GitHub, go to **Releases**, then **Draft a new release**, create the tag `v1.1.0` on `main`, and publish the release.

The workflow will run, see that 1.1.0 is already on npm, skip publishing, and check the CLI works against the new tag.

## Every release after that

1. In a pull request, bump the version in `cli/package.json` (and `cli/package-lock.json`, which `npm version` updates for you):

   ```bash
   cd cli
   npm version minor --no-git-tag-version   # or patch, or major
   ```

   Bump `mcp-server/pyproject.toml` and `mcp-server/src/ai_pm_toolkit_mcp/__init__.py` to the same version if the server changed.

2. Merge the pull request.
3. On GitHub, draft a new release with the tag `v` plus the new version (for example `v1.2.0`) on `main`, write a short summary of what changed, and publish it.

The [Publish CLI to npm](.github/workflows/release-cli.yml) workflow checks that the tag matches `cli/package.json`, runs a quick test against the release's content, and publishes to npm with provenance.

### Which version number?

- **Patch** (1.1.0 to 1.1.1): wording fixes and small corrections.
- **Minor** (1.1.0 to 1.2.0): new skills, prompts, templates or CLI features.
- **Major** (1.1.0 to 2.0.0): files moved or renamed, or anything that changes how people set up the toolkit.
