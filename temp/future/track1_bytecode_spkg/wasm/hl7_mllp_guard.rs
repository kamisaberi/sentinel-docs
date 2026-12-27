// File: hl7_mllp_guard.rs | Author: Kamran Saberifard, Mehr Astan University
#![no_std]
const VERDICT_PASS: i32 = 0;
const VERDICT_ALERT: i32 = 2;
const VERDICT_KERNEL_DROP: i32 = 3;

#[panic_handler]
fn panic(_info: &core::panic::PanicInfo) -> ! { loop {} }

fn has_sub(h: &[u8], n: &[u8]) -> bool {
    if n.is_empty() || h.len() < n.len() { return false; }
    let mut i = 0;
    while i <= h.len() - n.len() {
        if &h[i..i + n.len()] == n { return true; }
        i += 1;
    }
    false
}

#[no_mangle]
pub extern "C" fn sentinel_dissect(ptr: *const u8, len: u32) -> i32 {
    if ptr.is_null() || len == 0 { return VERDICT_PASS; }
    let buf = unsafe { core::slice::from_raw_parts(ptr, len as usize) };
    if buf.len() < 8 { return VERDICT_ALERT; }
    if buf[0] != 0x0B { return VERDICT_ALERT; } // MLLP VT start
    let n = buf.len();
    if buf[n - 2] != 0x1C || buf[n - 1] != 0x0D || &buf[1..5] != b"MSH|" {
        return VERDICT_KERNEL_DROP;
    }
    if has_sub(buf, b"RXO|OVERRIDE") || has_sub(buf, b"OBX|TAMPER") {
        return VERDICT_KERNEL_DROP;
    }
    VERDICT_PASS
}