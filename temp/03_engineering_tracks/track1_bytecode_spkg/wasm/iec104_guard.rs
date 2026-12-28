// File: iec104_guard.rs
// Author: Kamran Saberifard
// Affiliation: Department of Computer Engineering, Mehr Astan University,
//              Astaneh-ye Ashrafiyeh, Iran
// Real Rust #![no_std] Wasm3 dissector for IEC 60870-5-104 APCI/ASDU (:2404).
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
    // APCI minimum: start(1) + apdu_len(1) + control(4) = 6 bytes
    if buf.len() < 6 {
        return VERDICT_ALERT;
    }
    if buf[0] != 0x68 {
        return VERDICT_ALERT;
    }
    let apdu_len = buf[1] as usize;
    if apdu_len < 4 || apdu_len > 253 {
        return VERDICT_KERNEL_DROP;
    }
    if buf.len() < 2 + apdu_len {
        return VERDICT_ALERT;
    }
    // Check I-frame (bit 0 of control byte 0 == 0)
    if (buf[2] & 0x01) == 0 {
        if apdu_len < 10 || buf.len() < 12 {
            return VERDICT_ALERT;
        }
        let type_id = buf[6];
        let cot = buf[8] & 0x3F;
        let is_trip_cmd = matches!(type_id, 45 | 46 | 47 | 58 | 59 | 60);
        let is_act = cot == 6 || cot == 8;
        if is_trip_cmd && is_act {
            return VERDICT_KERNEL_DROP;
        }
    }
    VERDICT_PASS
}