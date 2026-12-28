// File: fix_itch_guard.rs | Author: Kamran Saberifard, Mehr Astan University
#![no_std]
const VERDICT_PASS: i32 = 0;
const VERDICT_ALERT: i32 = 2;
const VERDICT_KERNEL_DROP: i32 = 3;

#[panic_handler]
fn panic(_info: &core::panic::PanicInfo) -> ! { loop {} }

#[no_mangle]
pub extern "C" fn sentinel_dissect(ptr: *const u8, len: u32) -> i32 {
    if ptr.is_null() || len == 0 { return VERDICT_PASS; }
    let buf = unsafe { core::slice::from_raw_parts(ptr, len as usize) };
    if buf.len() < 12 { return VERDICT_ALERT; }
    // ITCH 5.0 Add Order ('A' = 36B, 'F' = 40B)
    if buf[0] == b'A' || buf[0] == b'F' {
        if buf.len() < 36 { return VERDICT_ALERT; }
        let shares = ((buf[20] as u32) << 24) | ((buf[21] as u32) << 16) | ((buf[22] as u32) << 8) | (buf[23] as u32);
        let price = ((buf[32] as u32) << 24) | ((buf[33] as u32) << 16) | ((buf[34] as u32) << 8) | (buf[35] as u32);
        if shares == 0 || shares > 100_000 || price == 0 {
            return VERDICT_KERNEL_DROP; // Fat-finger / zero-price collar
        }
        return VERDICT_PASS;
    }
    VERDICT_ALERT
}