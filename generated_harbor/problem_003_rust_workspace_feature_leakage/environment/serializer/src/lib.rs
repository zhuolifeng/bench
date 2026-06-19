pub fn encode(value: i32) -> String {
    if cfg!(feature = "legacy-format") {
        format!(r#"{{"value":"{}"}}"#, value)
    } else {
        format!(r#"{{"value":{}}}"#, value)
    }
}
