# Rust web backends

Rust framework and crate detection comes from declared `Cargo.toml` dependencies. Optional and target-specific dependencies still count as declared stack components. Workspace-inherited dependencies are resolved when the workspace root manifest is in the scanned project. Renamed dependencies use their `package` name. An unresolved `workspace = true` entry is not guessed.

Recon reads Rust source as text. It recognizes ordinary strings and Rust raw strings with zero or more `#` delimiters (`r"..."`, `r#"..."#`, `r##"..."##`); comments and delimiter characters inside those literals are skipped during route matching. It inventories literal Axum `.route()` declarations and visible same-file `.nest()` prefixes; Actix-web `web::resource()` routes and visible nested `web::scope()` prefixes, plus route attributes; and Rocket route attributes associated with same-file `mount(..., routes![...])` declarations. Imported route-macro aliases are resolved when visible. If mixed framework imports leave an attribute ambiguous and no scope or mount resolves it, recon labels it `rust route attribute`. Dynamic prefixes are not applied, and their route paths remain local. Cross-file router composition, macros that generate routes, and Warp filters are outside this inventory. A missing route in recon is not evidence that an endpoint does not exist.

## Authentication and middleware

- Axum extractors such as `Extension<User>` do not prove that every route has authentication. Trace router layers, `FromRequestParts` implementations, and each handler’s path to the authenticated identity. Check that protected routes cannot be reached from a router assembled without the auth layer.
- Actix `wrap` and `wrap_fn` order matters. Trace which scopes and resources receive each middleware and whether public routes are intentionally excluded.
- Rocket request guards and fairings can enforce authentication, but check that each sensitive handler actually requires the guard and that failures stop the request.
- Warp filters compose authentication with `.and(...)`; inspect the full filter chain and rejection handling. Recon does not inventory Warp routes.

## SQL and command execution

- `sqlx::query(&format!("... {}", value))` and Diesel `sql_query(format!(...))` build SQL text dynamically. Prefer placeholders and bound values such as `.bind(value)`. SQLx `query!` / `query_as!` macros and bound queries are not equivalent to formatted SQL; confirm how any dynamic identifiers are allowlisted.
- `std::process::Command::new("sh").arg("-c")` and its Tokio equivalent invoke a shell. A formatted or user-controlled command string can become shell injection. Prefer a fixed executable and separate arguments, and validate arguments that can be interpreted as options. `Command::new` with ordinary fixed arguments is not by itself a vulnerability.
- `unsafe` blocks are not automatically security bugs. Review the invariant the block relies on, pointer or aliasing assumptions, and whether untrusted values reach it.

## CORS, JWT, and HTML

- `tower_http::cors::CorsLayer::permissive()` or `very_permissive()` combined with credentials can expose authenticated responses to hostile origins. Check the effective origin and credential settings together; ordinary `CorsLayer::new()` and explicit allowlists are not permissive by default.
- With `jsonwebtoken`, `Validation::insecure_disable_signature_validation()` or disabled required validation checks can make attacker-controlled claims trusted. A `decode` call alone is only a lead: verify the key, algorithm, issuer, audience, expiry, and whether decoded claims make an authorization decision.
- Axum `Html(...)`, Tera’s `| safe`, and Askama’s raw/safe output paths bypass normal escaping. Trace dynamic values to these sinks and confirm escaping or sanitization occurs before rendering. Ordinary escaped template interpolation is safe by default.
- Tera `autoescape_on` configuration affects template behavior. Check the selected template extension and any `safe` filter; do not assume every template is escaped identically.

## File paths

- `PathBuf::join` does not establish containment. An absolute user path can replace the base path, and `..` can climb out of it. Trace user-controlled values through joins to file reads, writes, or serving. Canonicalize the resolved path and verify it remains under the intended canonical root, or map an authorized record to a server-controlled path.
- Framework file-serving helpers such as Actix `NamedFile` or Tower `ServeDir` have their own path handling. Review custom path construction around them rather than treating every `join` as unsafe.

## Common false positives and limits

- Recon hotspot results are leads. A formatted SQL string, shell call, permissive CORS setup, raw HTML sink, or path join needs data-flow and guard review before it is a finding.
- Rust hotspot patterns scan bounded windows of at most 20 lines and 5,000 characters; SQL format calls also have to close within those bounds. They remain lexical heuristics rather than complete Rust parsing or data-flow analysis. Raw-string SQL format literals are inspected for interpolation. Unterminated raw strings consume the remainder of the source for lexical matching, so extraction fails closed. In particular, `rust-path-join` requires a user-named join and file sink in the same statement. It does not connect separate statements or prove that a canonicalization/containment check is effective; silence is not evidence that containment was recognized.
- A JWT decoder used only to inspect untrusted claims before verification is not proof of an authentication bypass.
- Static route extraction does not evaluate Rust macros, runtime conditions, imported router builders, or dynamically generated paths.
- A declared optional dependency may not be enabled in the active build profile.
