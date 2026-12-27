// File: gtpu_ext_hdr_guard.rs | Author: Kamran Saberifard, Mehr Astan University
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
    if buf.len() < 8 { return VERDICT_ALERT; }
    if (buf[0] & 0xF0) != 0x30 { return VERDICT_ALERT; } // GTPv1 PT=1
    let teid = ((buf[4] as u32) << 24) | ((buf[5] as u32) << 16) | ((buf[6] as u32) << 8) | (buf[7] as u32);
    if teid == 0 || teid == 0xFFFF_FFFF { return VERDICT_KERNEL_DROP; }
    // If E/S/PN flags set, validate mandatory 4-byte optional header + bounded ext chain
    if (buf[0] & 0x07) != 0 {
        if buf.len() < 12 { return VERDICT_KERNEL_DROP; }
        let mut next = buf[11];
        let mut off = 12usize;
        let mut hops = 0u8;
        while next != 0 && hops < 8 {
            if off >= buf.len() { return VERDICT_KERNEL_DROP; }
            let ext_words = buf[off] as usize;
            if ext_words == 0 { return VERDICT_KERNEL_DROP; }
            let ext_bytes = ext_words * 4;
            if off + ext_bytes > buf.len() { return VERDICT_KERNEL_DROP; }
            next = buf[off + ext_bytes - 1];
            off += ext_bytes;
            hops += 1;
        }
        if next != 0 { return VERDICT_KERNEL_DROP; }
    }
    VERDICT_PASS
}