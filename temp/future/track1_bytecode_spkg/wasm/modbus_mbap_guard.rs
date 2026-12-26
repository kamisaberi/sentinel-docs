// File: modbus_mbap_guard.rs
// Author: Kamran Saberifard
// Affiliation: Department of Computer Engineering, Mehr Astan University,
//              Astaneh-ye Ashrafiyeh, Iran
// Real Rust #![no_std] Wasm3 dissector for Modbus TCP MBAP frames (:502).
// Verdicts match blackbox-sentinel/include/sentinel/sdk/abi.hpp exactly:
//   0 = SENTINEL_VERDICT_PASS
//   2 = SENTINEL_VERDICT_ALERT
//   3 = SENTINEL_VERDICT_KERNEL_DROP

#![no_std]

const VERDICT_PASS: i32 = 0;
const VERDICT_ALERT: i32 = 2;
const VERDICT_KERNEL_DROP: i32 = 3;

#[panic_handler]
fn panic(_info: &core::panic::PanicInfo) -> ! {
    loop {}
}

#[no_mangle]
pub extern "C" fn sentinel_dissect(ptr: *const u8, len: u32) -> i32 {
    if ptr.is_null() || len == 0 {
        return VERDICT_PASS;
    }
    let buf = unsafe { core::slice::from_raw_parts(ptr, len as usize) };
    // MBAP (7 bytes) + Function Code (1 byte) = min 8 bytes
    if buf.len() < 8 {
        return VERDICT_ALERT;
    }
    let proto_id = ((buf[2] as u16) << 8) | (buf[3] as u16);
    if proto_id != 0x0000 {
        return VERDICT_ALERT;
    }
    let mbap_len = ((buf[4] as u16) << 8) | (buf[5] as u16);
    // unit_id (1B) + PDU (min 1B, max 253B)
    if mbap_len < 2 || mbap_len > 254 {
        return VERDICT_KERNEL_DROP;
    }
    if (buf.len() as u16) < 6 + mbap_len {
        return VERDICT_ALERT;
    }
    let fc = buf[7];
    match fc {
        0x01 | 0x02 | 0x03 | 0x04 | 0x2B => VERDICT_PASS,
        0x05 | 0x06 | 0x08 | 0x0F | 0x10 | 0x16 | 0x17 => VERDICT_KERNEL_DROP,
        _ => VERDICT_ALERT,
    }
}