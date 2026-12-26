// File: iec104_guard.rs
// Author: Kamran Saberifard
// Affiliation: Department of Computer Engineering, Mehr Astan University,
//              Astaneh-ye Ashrafiyeh, Iran
// Real Rust #![no_std] Wasm3 dissector for IEC 60870-5-104 APCI/ASDU (:2404).
// Verdicts: 0 = PASS, 1 = ALERT (malformed), 2 = DROP (unauthorized trip command).

#![no_std]

#[panic_handler]
fn panic(_info: &core::panic::PanicInfo) -> ! {
    loop {}
}

#[no_mangle]
pub extern "C" fn sentinel_dissect(ptr: *const u8, len: u32) -> i32 {
    if ptr.is_null() || len == 0 {
        return 0;
    }
    let buf = unsafe { core::slice::from_raw_parts(ptr, len as usize) };
    // APCI minimum length: start(1) + apdu_len(1) + control(4) = 6 bytes
    if buf.len() < 6 {
        return 1;
    }
    if buf[0] != 0x68 {
        return 1; // Invalid IEC-104 start byte
    }
    let apdu_len = buf[1] as usize;
    if apdu_len < 4 || apdu_len > 253 {
        return 2; // Out-of-spec APDU length
    }
    if buf.len() < 2 + apdu_len {
        return 1; // Truncated frame
    }
    // Check I-frame (bit 0 of ctrl byte 0 == 0)
    if (buf[2] & 0x01) == 0 {
        if apdu_len < 10 || buf.len() < 12 {
            return 1; // Malformed I-frame ASDU header
        }
        let type_id = buf[6];
        let cot = buf[8] & 0x3F;
        // Single (45), Double (46), Regulating Step (47) command activation/deactivation
        let is_trip_cmd = matches!(type_id, 45 | 46 | 47 | 58 | 59 | 60);
        let is_act = cot == 6 || cot == 8;
        if is_trip_cmd && is_act {
            return 2; // Block Industroyer-style breaker trip command
        }
    }
    0
}