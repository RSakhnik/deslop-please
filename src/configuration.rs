//! Which Rust configuration of the workspace is checked: a target and the
//! features, chosen by the flags `cargo check` takes. One configuration is
//! checked per run — the host's target with default features unless the flags
//! say otherwise — and code behind a `cfg` that configuration leaves off is
//! skipped. Custom `--cfg` flags in `CARGO_ENCODED_RUSTFLAGS` / `RUSTFLAGS`
//! are also honored.

use std::collections::BTreeSet;
use std::fmt;

/// `--target`, `--features`, `--all-features` and `--no-default-features`, as
/// `cargo check --workspace` reads them: a feature is turned on in every
/// member that has it, and `member/feature` in that member only.
#[derive(Debug, Default, PartialEq, Eq, Hash)]
pub struct Configuration {
    target: Option<String>,
    features: BTreeSet<String>,
    all_features: bool,
    no_default_features: bool,
}

impl Configuration {
    /// `--target <triple>`: one target per run.
    pub fn target(&mut self, triple: &str) -> Result<(), String> {
        if triple.is_empty() {
            return Err("'--target' needs a target triple".to_owned());
        }
        match &self.target {
            Some(other) if other != triple => Err(format!(
                "'--target {other}' and '--target {triple}': only one target per run \
                 is supported, so run once for each"
            )),
            _ => {
                self.target = Some(triple.to_owned());
                Ok(())
            }
        }
    }

    /// `--features <features>`: separated by commas or spaces, as cargo
    /// takes them.
    pub fn features(&mut self, list: &str) {
        let names = list
            .split(|c: char| c == ',' || c.is_whitespace())
            .filter(|name| !name.is_empty());
        self.features.extend(names.map(str::to_owned));
    }

    pub fn all_features(&mut self) {
        self.all_features = true;
    }

    pub fn no_default_features(&mut self) {
        self.no_default_features = true;
    }

    /// The host's target with default features: what no flag changes.
    #[cfg(test)]
    pub fn is_default(&self) -> bool {
        *self == Configuration::default()
    }

    /// The target triple `--target` names, if any.
    pub fn target_triple(&self) -> Option<&str> {
        self.target.as_deref()
    }

    /// The target OS `--target` names, or the host's when it names none.
    pub fn target_os(&self) -> &str {
        if let Some(triple) = &self.target {
            if triple.contains("windows") {
                return "windows";
            }
            if triple.contains("darwin") || triple.contains("macos") {
                return "macos";
            }
            if triple.contains("linux") {
                return "linux";
            }
            if triple.contains("freebsd") {
                return "freebsd";
            }
            if triple.contains("wasm") {
                return "unknown";
            }
        }
        std::env::consts::OS
    }

    /// The target family `--target` names, or the host's: `unix`, `windows`, or `wasm`.
    pub fn target_family(&self) -> &str {
        match self.target_os() {
            "windows" => "windows",
            "unknown" => "wasm",
            _ => "unix",
        }
    }

    /// The features `--features` names, on top of the default ones.
    pub fn feature_names(&self) -> &BTreeSet<String> {
        &self.features
    }

    /// Whether `--all-features` asks for every feature of every member.
    pub fn all_features_selected(&self) -> bool {
        self.all_features
    }

    /// Whether `--no-default-features` leaves the `default` feature off.
    pub fn no_default_features_selected(&self) -> bool {
        self.no_default_features
    }
}

/// `--target x86_64-pc-windows-msvc --features a,b`: the flags that choose it.
impl fmt::Display for Configuration {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        let mut flags = Vec::new();
        if let Some(triple) = &self.target {
            flags.extend(["--target".to_owned(), triple.clone()]);
        }
        if !self.features.is_empty() {
            let features: Vec<&str> = self.features.iter().map(String::as_str).collect();
            flags.extend(["--features".to_owned(), features.join(",")]);
        }
        if self.all_features {
            flags.push("--all-features".to_owned());
        }
        if self.no_default_features {
            flags.push("--no-default-features".to_owned());
        }
        f.write_str(&flags.join(" "))
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn features_are_separated_by_commas_or_spaces_and_given_any_number_of_times() {
        let mut configuration = Configuration::default();
        configuration.features("b, a  member/c,,");
        configuration.features("d");
        configuration.features("");
        let names: Vec<&str> = configuration
            .feature_names()
            .iter()
            .map(String::as_str)
            .collect();
        assert_eq!(names, ["a", "b", "d", "member/c"]);
        assert_eq!(configuration.to_string(), "--features a,b,d,member/c");
    }

    #[test]
    fn the_default_configuration_has_no_flags() {
        let configuration = Configuration::default();
        assert!(configuration.is_default());
        assert_eq!(configuration.target_triple(), None);
        assert_eq!(configuration.target_os(), std::env::consts::OS);
        assert!(configuration.feature_names().is_empty());
        assert!(!configuration.all_features_selected());
        assert!(!configuration.no_default_features_selected());
        assert_eq!(configuration.to_string(), "");
    }

    #[test]
    fn each_flag_sets_target_and_feature_selection() {
        let mut configuration = Configuration::default();
        configuration.target("x86_64-pc-windows-msvc").unwrap();
        configuration.features("a");
        configuration.all_features();
        configuration.no_default_features();
        assert_eq!(
            configuration.target_triple(),
            Some("x86_64-pc-windows-msvc")
        );
        assert_eq!(configuration.target_os(), "windows");
        assert_eq!(configuration.target_family(), "windows");
        assert!(configuration.all_features_selected());
        assert!(configuration.no_default_features_selected());
        assert_eq!(
            configuration.to_string(),
            "--target x86_64-pc-windows-msvc --features a --all-features --no-default-features"
        );
    }

    #[test]
    fn one_target_and_not_two() {
        let mut configuration = Configuration::default();
        configuration.target("aarch64-apple-darwin").unwrap();
        configuration.target("aarch64-apple-darwin").unwrap();
        assert_eq!(configuration.target_os(), "macos");
        assert_eq!(configuration.target_family(), "unix");
        let two = configuration.target("x86_64-pc-windows-msvc").unwrap_err();
        assert!(two.contains("one target per run"), "{two}");
        assert!(configuration.target("").is_err());
    }
}
