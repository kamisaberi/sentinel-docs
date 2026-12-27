// File: knxnet_ip_guard.rs | Author: Kamran Saberifard, Mehr Astan University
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
    if buf[0] != 0x06 || buf[1] != 0x10 { return VERDICT_ALERT; } // Header len=6, v1.0
    let total_len = ((buf[4] as usize) << 8) | (buf[5] as usize);
    if total_len < 6 || total_len > buf.len() { return VERDICT_KERNEL_DROP; }
    let svc = ((buf[2] as u16) << 8) | (buf[3] as u16);
    // Block unauthorized DEVICE_CONFIGURATION_REQUEST (0x0310) / RESET_REQUEST (0x0207)
    if svc == 0x0310 || svc == 0x0207 {
        return VERDICT_KERNEL_DROP;
    }
    VERDICT_PASS
}