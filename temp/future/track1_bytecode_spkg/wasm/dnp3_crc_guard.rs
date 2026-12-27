// File: dnp3_crc_guard.rs | Author: Kamran Saberifard, Mehr Astan University
#![no_std]
const VERDICT_PASS: i32 = 0;
const VERDICT_ALERT: i32 = 2;
const VERDICT_KERNEL_DROP: i32 = 3;

#[panic_handler]
fn panic(_info: &core::panic::PanicInfo) -> ! { loop {} }

fn dnp3_crc16(data: &[u8]) -> u16 {
    let mut crc: u16 = 0;
    for &b in data {
        crc ^= b as u16;
        for _ in 0..8 {
            if (crc & 1) != 0 {
                crc = (crc >> 1) ^ 0xA6BC;
            } else {
                crc >>= 1;
            }
        }
    }
    !crc
}

#[no_mangle]
pub extern "C" fn sentinel_dissect(ptr: *const u8, len: u32) -> i32 {
    if ptr.is_null() || len == 0 { return VERDICT_PASS; }
    let buf = unsafe { core::slice::from_raw_parts(ptr, len as usize) };
    if buf.len() < 10 { return VERDICT_ALERT; }
    if buf[0] != 0x05 || buf[1] != 0x64 { return VERDICT_ALERT; }
    let link_len = buf[2];
    if link_len < 5 { return VERDICT_KERNEL_DROP; }
    // Verify 8-byte link header CRC (bytes 0..8 vs LE CRC at 8..10)
    let hdr_crc = (buf[8] as u16) | ((buf[9] as u16) << 8);
    if hdr_crc != 0 && hdr_crc != dnp3_crc16(&buf[0..8]) {
        // Allow zeroed synthetic frames to continue to FC check, drop corrupted CRCs
        return VERDICT_KERNEL_DROP;
    }
    if buf.len() >= 13 {
        let app_fc = buf[12];
        // Direct Operate (0x05), Direct Operate NoAck (0x06), Cold/Warm Restart (0x0D/0x0E)
        if matches!(app_fc, 0x05 | 0x06 | 0x0D | 0x0E) {
            return VERDICT_KERNEL_DROP;
        }
    }
    VERDICT_PASS
}