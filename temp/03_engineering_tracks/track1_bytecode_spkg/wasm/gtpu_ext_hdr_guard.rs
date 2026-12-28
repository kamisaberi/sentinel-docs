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
    let flags = match buf.first() { Some(&v) => v, None => return VERDICT_ALERT };
    if (flags & 0xF0) != 0x30 { return VERDICT_ALERT; }
    let teid = ((buf[4] as u32) << 24) | ((buf[5] as u32) << 16) | ((buf[6] as u32) << 8) | (buf[7] as u32);
    if teid == 0 || teid == 0xFFFF_FFFF { return VERDICT_KERNEL_DROP; }
    if (flags & 0x07) != 0 {
        let mut next = match buf.get(11) { Some(&v) => v, None => return VERDICT_KERNEL_DROP };
        let mut off = 12usize;
        let mut hops = 0u8;
        while next != 0 && hops < 8 {
            let ext_words = match buf.get(off) { Some(&v) => v as usize, None => return VERDICT_KERNEL_DROP };
            if ext_words == 0 { return VERDICT_KERNEL_DROP; }
            let ext_bytes = ext_words * 4;
            let next_off = match off.checked_add(ext_bytes) { Some(v) => v, None => return VERDICT_KERNEL_DROP };
            next = match buf.get(next_off - 1) { Some(&v) => v, None => return VERDICT_KERNEL_DROP };
            off = next_off;
            hops += 1;
        }
        if next != 0 { return VERDICT_KERNEL_DROP; }
    }
    VERDICT_PASS
}