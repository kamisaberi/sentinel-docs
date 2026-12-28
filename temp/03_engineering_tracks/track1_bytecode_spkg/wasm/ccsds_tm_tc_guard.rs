// File: ccsds_tm_tc_guard.rs | Author: Kamran Saberifard, Mehr Astan University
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
    if buf.len() < 6 { return VERDICT_ALERT; }
    let version = (buf[0] >> 5) & 0x07;
    if version != 0 { return VERDICT_KERNEL_DROP; } // CCSDS 133.0-B-2 requires version 0
    let is_tc = (buf[0] & 0x10) != 0;
    let apid = (((buf[0] & 0x07) as u16) << 8) | (buf[1] as u16);
    let data_len_field = (((buf[4] as usize) << 8) | (buf[5] as usize)) + 1;
    if 6 + data_len_field > buf.len() { return VERDICT_KERNEL_DROP; }
    // Block unauthorized high-criticality telecommand APIDs (0x0100..0x01FF) or idle APID TC
    if is_tc && ((0x0100..=0x01FF).contains(&apid) || apid == 0x07FF) {
        return VERDICT_KERNEL_DROP;
    }
    VERDICT_PASS
}