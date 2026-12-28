// File: profinet_dcp_guard.rs | Author: Kamran Saberifard, Mehr Astan University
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
    if buf.len() < 18 { return VERDICT_ALERT; }
    let etype = ((buf[12] as u16) << 8) | (buf[13] as u16);
    if etype != 0x8892 { return VERDICT_ALERT; }
    let frame_id = ((buf[14] as u16) << 8) | (buf[15] as u16);
    // DCP Identify/Get/Set frames (0xFEFC..0xFEFF)
    if (0xFEFC..=0xFEFF).contains(&frame_id) && buf.len() >= 26 {
        let service_id = buf[16];
        let service_type = buf[17];
        // ServiceID Set (0x04) Request (0x00) or Hello/Reset override
        if service_id == 0x04 && service_type == 0x00 {
            return VERDICT_KERNEL_DROP;
        }
    }
    VERDICT_PASS
}