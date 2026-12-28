// File: canfd_j1939_guard.rs | Author: Kamran Saberifard, Mehr Astan University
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
    if buf.len() < 16 { return VERDICT_ALERT; } // SocketCAN struct canfd_frame header+data
    let can_id = (buf[0] as u32) | ((buf[1] as u32) << 8) | ((buf[2] as u32) << 16) | ((buf[3] as u32) << 24);
    let dlc = buf[4] as usize;
    if dlc > 64 || 8 + dlc > buf.len() { return VERDICT_KERNEL_DROP; }
    let pgn = (can_id >> 8) & 0x3FFFF;
    // Block unauthorized J1939 proprietary steering/brake override PGNs (0xEF00, 0xFE00)
    if (can_id & 0x8000_0000) != 0 && (pgn == 0x0EF00 || pgn == 0x0FE00) {
        return VERDICT_KERNEL_DROP;
    }
    VERDICT_PASS
}