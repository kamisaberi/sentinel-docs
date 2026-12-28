// File: mavlink_v2_sig_guard.rs | Author: Kamran Saberifard, Mehr Astan University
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
    if buf[0] != 0xFD { return VERDICT_ALERT; } // MAVLink v2 start byte
    let plen = buf[1] as usize;
    let incompat_flags = buf[2];
    let signed = (incompat_flags & 0x01) != 0;
    let min_expected = 10 + plen + 2 + if signed { 13 } else { 0 };
    if buf.len() < min_expected { return VERDICT_KERNEL_DROP; }
    let msg_id = (buf[7] as u32) | ((buf[8] as u32) << 8) | ((buf[9] as u32) << 16);
    // Require MAVLink v2 cryptographic signature on COMMAND_LONG (76), COMMAND_INT (75),
    // and SET_POSITION_TARGET_GLOBAL_INT (86)
    if !signed && matches!(msg_id, 75 | 76 | 86) {
        return VERDICT_KERNEL_DROP;
    }
    VERDICT_PASS
}