// File: dicom_dimse_guard.rs | Author: Kamran Saberifard, Mehr Astan University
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
    let pdu_type = buf[0];
    if pdu_type == 0 || pdu_type > 7 { return VERDICT_ALERT; }
    let pdu_len = ((buf[2] as u32) << 24) | ((buf[3] as u32) << 16) | ((buf[4] as u32) << 8) | (buf[5] as u32);
    if pdu_len > 16 * 1024 * 1024 || 6 + (pdu_len as usize) > buf.len() {
        return VERDICT_KERNEL_DROP;
    }
    // Block A-ABORT (0x07) session termination or P-DATA-TF (0x04) flagged override (0x03)
    if pdu_type == 7 || (pdu_type == 4 && buf.len() >= 12 && (buf[11] & 0x03) == 0x03) {
        return VERDICT_KERNEL_DROP;
    }
    VERDICT_PASS
}