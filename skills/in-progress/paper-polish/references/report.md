# Packaging and final reply

## Before delivery

For a full revision, keep one clearly named current manuscript PDF at the project root. Archive superseded manuscript builds without overwriting earlier versions. Leave source PDFs, unrelated files and original inputs alone. Respect narrower scopes, especially audits.

Update the README with the entry point, dependencies and versions, data and figure generation steps, build commands, output path and expected page, figure and table counts. Include the necessary sources, bibliography, styles, scripts and permitted inputs in the source archive. Document any unavailable dependencies or restricted inputs.

Extract the **actual archive** into an empty directory outside the project. Follow only its README, without cached build products or paths back to the original working tree. Check the new build status, log and PDF. Compare page count, embedded fonts, figures, tables, citations, cross-references and rendered pages with the delivered version. Binary identity is unnecessary. If you fix the package, recreate and retest it.

## Reply in the user's language

1. **First line**: when a finished PDF was produced, give a clickable link and its actual absolute path. For a Windows-mounted file under WSL, include the Windows path from `wslpath -w` too. Verify that the linked file exists and opens. For an audit or failed build, lead with the finding or blocker and make clear whether a new PDF exists.
2. **Key changes or findings**: summarize the important decisions and affected files or pages. For numerical conflicts give both values, sources, likely cause and resolution or open question. Identify any authorized research additions separately.
3. **Checks**: give relevant results for calculations, compiler exit status, log errors and warnings by category, page count, fonts and page inspection. Link the source package and state whether a clean rebuild matched.
4. **Open items**: identify missing evidence, unreproducible figures and author decisions. Mark skipped or impossible checks “unverified” (“未验证” in Chinese), with a reason. Avoid claims of publication readiness.
