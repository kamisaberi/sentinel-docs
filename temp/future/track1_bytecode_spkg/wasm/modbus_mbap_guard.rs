// File: modbus_mbap_guard.rs
// Author: Kamran Saberifard
// Affiliation: Department of Computer Engineering, Mehr Astan University,
//              Astaneh-ye Ashrafiyeh, Iran
// Real Rust #![no_std] Wasm3 dissector for Modbus TCP MBAP frames (:502).
// Verdicts: 0 = PASS, 1 = ALERT (malformed), 2 = DROP (unauthorized write/diag).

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
    // Expect MBAP (7 bytes) + Function Code (1 byte) = min 8 bytes
    if buf.len() < 8 {
        return 1; // Truncated MBAP
    }
    let proto_id = ((buf[2] as u16) << 8) | (buf[3] as u16);
    if proto_id != 0x0000 {
        return 1; // Invalid Modbus Protocol ID
    }
    let mbap_len = ((buf[4] as u16) << 8) | (buf[5] as u16);
    // Length counts unit_id (1B) + PDU (min 1B, max 253B)
    if mbap_len < 2 || mbap_len > 254 {
        return 2; // Smuggled / out-of-bounds MBAP length
    }
    if (buf.len() as u16) < 6 + mbap_len {
        return 1; // Incomplete payload vs MBAP header
    }
    let fc = buf[7];
    match fc {
        // Read-only telemetry allowed
        0x01 | 0x02 | 0x03 | 0x04 | 0x2B => 0,
        // Unauthorized coil/register writes & diagnostics dropped
        0x05 | 0x06 | 0x08 | 0x0F | 0x10 | 0x16 | 0x17 => 2,
        // Unknown / vendor function codes flagged
        _ => 1,
    }
}