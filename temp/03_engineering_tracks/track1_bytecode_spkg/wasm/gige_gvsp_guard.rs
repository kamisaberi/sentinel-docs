// File: gige_gvsp_guard.rs | Author: Kamran Saberifard, Mehr Astan University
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
    if buf[0] != 0x42 { return VERDICT_ALERT; } // GVCP magic key
    let cmd = ((buf[2] as u16) << 8) | (buf[3] as u16);
    let plen = ((buf[4] as usize) << 8) | (buf[5] as usize);
    if 8 + plen > buf.len() { return VERDICT_KERNEL_DROP; }
    // Block unauthorized GVCP WRITEREG_CMD (0x0082) and WRITEMEM_CMD (0x0086)
    if cmd == 0x0082 || cmd == 0x0086 {
        return VERDICT_KERNEL_DROP;
    }
    VERDICT_PASS
}