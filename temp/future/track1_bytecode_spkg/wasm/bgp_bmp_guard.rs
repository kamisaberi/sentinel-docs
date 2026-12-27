// File: bgp_bmp_guard.rs | Author: Kamran Saberifard, Mehr Astan University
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
    if buf.len() < 19 { return VERDICT_ALERT; }
    let mut i = 0;
    while i < 16 {
        if buf[i] != 0xFF { return VERDICT_ALERT; }
        i += 1;
    }
    let msg_len = ((buf[16] as usize) << 8) | (buf[17] as usize);
    if msg_len < 19 || msg_len > 4096 || msg_len > buf.len() { return VERDICT_KERNEL_DROP; }
    let msg_type = buf[18];
    if msg_type == 3 { return VERDICT_KERNEL_DROP; } // BGP NOTIFICATION error/hijack
    if msg_type == 2 {
        if msg_len < 23 { return VERDICT_KERNEL_DROP; }
        let withdrawn = ((buf[19] as usize) << 8) | (buf[20] as usize);
        if 23 + withdrawn > msg_len { return VERDICT_KERNEL_DROP; }
        let path_len = ((buf[21 + withdrawn] as usize) << 8) | (buf[22 + withdrawn] as usize);
        if 23 + withdrawn + path_len > msg_len { return VERDICT_KERNEL_DROP; }
    }
    VERDICT_PASS
}