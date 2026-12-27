// File: coap_dtls_guard.rs | Author: Kamran Saberifard, Mehr Astan University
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
    if buf.len() < 4 { return VERDICT_ALERT; }
    let ver = (buf[0] >> 6) & 0x03;
    let tkl = (buf[0] & 0x0F) as usize;
    if ver != 1 || tkl > 8 || 4 + tkl > buf.len() { return VERDICT_KERNEL_DROP; }
    let code = buf[1];
    // Block unauthorized POST(2)/PUT(3)/DELETE(4) actuator mutations
    if matches!(code, 2 | 3 | 4) {
        return VERDICT_KERNEL_DROP;
    }
    VERDICT_PASS
}