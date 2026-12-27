// File: rtsp_sdp_guard.rs | Author: Kamran Saberifard, Mehr Astan University
#![no_std]
const VERDICT_PASS: i32 = 0;
const VERDICT_ALERT: i32 = 2;
const VERDICT_KERNEL_DROP: i32 = 3;

#[panic_handler]
fn panic(_info: &core::panic::PanicInfo) -> ! { loop {} }

fn has_sub(h: &[u8], n: &[u8]) -> bool {
    if n.is_empty() || h.len() < n.len() { return false; }
    let limit = h.len() - n.len();
    let mut i = 0;
    while i <= limit {
        let mut j = 0;
        let mut eq = true;
        while j < n.len() {
            if h.get(i + j).copied() != n.get(j).copied() {
                eq = false;
                break;
            }
            j += 1;
        }
        if eq { return true; }
        i += 1;
    }
    false
}

#[no_mangle]
pub extern "C" fn sentinel_dissect(ptr: *const u8, len: u32) -> i32 {
    if ptr.is_null() || len == 0 { return VERDICT_PASS; }
    let buf = unsafe { core::slice::from_raw_parts(ptr, len as usize) };
    if buf.len() < 8 { return VERDICT_ALERT; }
    if !has_sub(buf, b"RTSP/") { return VERDICT_ALERT; }
    if has_sub(buf, b"TEARDOWN ") || has_sub(buf, b"../") {
        return VERDICT_KERNEL_DROP;
    }
    VERDICT_PASS
}