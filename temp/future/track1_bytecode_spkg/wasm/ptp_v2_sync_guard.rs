// File: ptp_v2_sync_guard.rs | Author: Kamran Saberifard, Mehr Astan University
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
    if buf.len() < 34 { return VERDICT_ALERT; }
    let off = if buf[12] == 0x88 && buf[13] == 0xF7 { 14 } else { 0 };
    if buf.len() < off + 34 { return VERDICT_ALERT; }
    if (buf[off + 1] & 0x0F) != 2 { return VERDICT_KERNEL_DROP; } // Require PTPv2
    let msg_type = buf[off] & 0x0F;
    // Block Announce clock-master hijack claiming priority1 == 0
    if msg_type == 0x0B && buf.len() >= off + 48 && buf[off + 47] == 0 {
        return VERDICT_KERNEL_DROP;
    }
    VERDICT_PASS
}