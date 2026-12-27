// File: opcua_binary_guard.rs | Author: Kamran Saberifard, Mehr Astan University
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
    let mtype = [buf[0], buf[1], buf[2]];
    let valid_hdr = mtype == *b"HEL" || mtype == *b"ACK" || mtype == *b"OPN" ||
                    mtype == *b"MSG" || mtype == *b"CLO" || mtype == *b"ERR";
    if !valid_hdr { return VERDICT_ALERT; }
    let chunk = buf[3];
    if chunk != b'F' && chunk != b'C' && chunk != b'A' { return VERDICT_KERNEL_DROP; }
    let msg_sz = (buf[4] as u32) | ((buf[5] as u32) << 8) | ((buf[6] as u32) << 16) | ((buf[7] as u32) << 24);
    if msg_sz < 8 || msg_sz > 65536 { return VERDICT_KERNEL_DROP; }
    if mtype == *b"CLO" || (mtype == *b"MSG" && chunk == b'A') {
        return VERDICT_KERNEL_DROP;
    }
    VERDICT_PASS
}