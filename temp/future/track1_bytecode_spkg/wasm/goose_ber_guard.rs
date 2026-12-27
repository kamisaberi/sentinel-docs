// File: goose_ber_guard.rs | Author: Kamran Saberifard, Mehr Astan University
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
    if buf.len() < 24 { return VERDICT_ALERT; }
    let etype = ((buf[12] as u16) << 8) | (buf[13] as u16);
    if etype != 0x88B8 { return VERDICT_ALERT; }
    let pdu_len = ((buf[16] as usize) << 8) | (buf[17] as usize);
    if pdu_len < 8 || 14 + pdu_len > buf.len() { return VERDICT_KERNEL_DROP; }
    // Expect ASN.1 BER goosePdu tag 0x61 at offset 22
    if buf[22] != 0x61 { return VERDICT_KERNEL_DROP; }
    // Detect spoofed simulation bit (0x80 in Reserved1[0]) or zero-length BER
    if (buf[18] & 0x80) != 0 || buf[23] == 0 {
        return VERDICT_KERNEL_DROP;
    }
    VERDICT_PASS
}