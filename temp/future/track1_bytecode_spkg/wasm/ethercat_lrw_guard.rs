// File: ethercat_lrw_guard.rs | Author: Kamran Saberifard, Mehr Astan University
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
    if buf.len() < 28 { return VERDICT_ALERT; }
    let etype = ((buf[12] as u16) << 8) | (buf[13] as u16);
    if etype != 0x88A4 { return VERDICT_ALERT; }
    let hdr = (buf[14] as u16) | ((buf[15] as u16) << 8);
    let dlen = (hdr & 0x07FF) as usize;
    let ftype = (hdr >> 12) & 0x0F;
    if ftype != 1 || dlen < 12 || 16 + dlen > buf.len() {
        return VERDICT_KERNEL_DROP;
    }
    let cmd = buf[16];
    // Reject unauthorized broadcast/physical write overrides (cmd 0, 5, 8, 9, >14)
    if cmd == 0 || cmd == 5 || cmd == 8 || cmd == 9 || cmd > 14 {
        return VERDICT_KERNEL_DROP;
    }
    VERDICT_PASS
}