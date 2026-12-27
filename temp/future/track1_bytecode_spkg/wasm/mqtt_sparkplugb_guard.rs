// File: mqtt_sparkplugb_guard.rs | Author: Kamran Saberifard, Mehr Astan University
#![no_std]
const VERDICT_PASS: i32 = 0;
const VERDICT_ALERT: i32 = 2;
const VERDICT_KERNEL_DROP: i32 = 3;

#[panic_handler]
fn panic(_info: &core::panic::PanicInfo) -> ! { loop {} }

fn contains_bytes(haystack: &[u8], needle: &[u8]) -> bool {
    if needle.is_empty() || haystack.len() < needle.len() { return false; }
    let end = haystack.len() - needle.len() + 1;
    let mut i = 0;
    while i < end {
        if &haystack[i..i + needle.len()] == needle { return true; }
        i += 1;
    }
    false
}

#[no_mangle]
pub extern "C" fn sentinel_dissect(ptr: *const u8, len: u32) -> i32 {
    if ptr.is_null() || len == 0 { return VERDICT_PASS; }
    let buf = unsafe { core::slice::from_raw_parts(ptr, len as usize) };
    if buf.len() < 4 { return VERDICT_ALERT; }
    let pkt_type = (buf[0] >> 4) & 0x0F;
    if pkt_type == 0 || pkt_type > 14 { return VERDICT_KERNEL_DROP; }
    // PUBLISH (3): inspect Sparkplug B NCMD / DCMD actuator command topics
    if pkt_type == 3 {
        if contains_bytes(buf, b"/NCMD/") || contains_bytes(buf, b"/DCMD/") {
            return VERDICT_KERNEL_DROP;
        }
    }
    VERDICT_PASS
}