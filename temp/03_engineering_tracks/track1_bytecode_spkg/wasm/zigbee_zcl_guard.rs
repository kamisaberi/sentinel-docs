// File: zigbee_zcl_guard.rs | Author: Kamran Saberifard, Mehr Astan University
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
    if buf.len() < 3 { return VERDICT_ALERT; }
    let fc = buf[0];
    let frame_type = fc & 0x03;
    if frame_type > 1 { return VERDICT_KERNEL_DROP; }
    let cmd_off = if (fc & 0x04) != 0 { 4 } else { 2 };
    if cmd_off >= buf.len() { return VERDICT_ALERT; }
    let cmd_id = buf[cmd_off];
    // Cluster-specific (1): block DoorLock Unlock / Off / Reset-to-Factory commands
    if frame_type == 1 && matches!(cmd_id, 0x00 | 0x01 | 0xF0) {
        return VERDICT_KERNEL_DROP;
    }
    VERDICT_PASS
}