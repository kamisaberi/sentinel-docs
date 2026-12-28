// File: stanag_4586_guard.rs | Author: Kamran Saberifard, Mehr Astan University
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
    if buf[0] != 0x53 || buf[1] != 0x34 { return VERDICT_ALERT; } // 'S4' DLI header
    let msg_len = ((buf[2] as usize) << 8) | (buf[3] as usize);
    if msg_len < 12 || msg_len > buf.len() { return VERDICT_KERNEL_DROP; }
    let msg_type = buf[4];
    let seq = ((buf[6] as u16) << 8) | (buf[7] as u16);
    // Reject zero-sequence replay or unauthorized Steering/Payload Release (0x2A, 0x2F)
    if seq == 0 || msg_type == 0x2A || msg_type == 0x2F {
        return VERDICT_KERNEL_DROP;
    }
    VERDICT_PASS
}