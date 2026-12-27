// File: lorawan_phy_guard.rs | Author: Kamran Saberifard, Mehr Astan University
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
    let mhdr = buf[0];
    if (mhdr & 0x1F) != 0 { return VERDICT_KERNEL_DROP; } // Non-zero RFU or Major != LoRaWAN R1
    let mtype = (mhdr >> 5) & 0x07;
    if mtype == 0 && buf.len() != 23 { return VERDICT_KERNEL_DROP; } // Join-Request must be 23B
    if mtype >= 2 && mtype <= 5 {
        let fopts_len = (buf[5] & 0x0F) as usize;
        if 8 + fopts_len + 4 > buf.len() { return VERDICT_KERNEL_DROP; }
        if mtype == 5 { return VERDICT_KERNEL_DROP; } // Block unverified Confirmed Data Down
    }
    VERDICT_PASS
}