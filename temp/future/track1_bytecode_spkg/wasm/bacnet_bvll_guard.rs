// File: bacnet_bvll_guard.rs | Author: Kamran Saberifard, Mehr Astan University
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
    if buf[0] != 0x81 { return VERDICT_ALERT; } // BACnet/IP BVLC type
    let bvlc_len = ((buf[2] as usize) << 8) | (buf[3] as usize);
    if bvlc_len < 4 || bvlc_len > buf.len() { return VERDICT_KERNEL_DROP; }
    // Original-Unicast-NPDU (0x0A) or Original-Broadcast-NPDU (0x0B)
    if (buf[1] == 0x0A || buf[1] == 0x0B) && buf.len() >= 10 {
        let apdu_type = (buf[6] >> 4) & 0x0F;
        let service = buf[9];
        // Confirmed-Request (0): block WriteProperty (0x0F), WritePropMult (0x10),
        // DeviceCommControl (0x11), ReinitializeDevice (0x14)
        if apdu_type == 0 && matches!(service, 0x0F | 0x10 | 0x11 | 0x14) {
            return VERDICT_KERNEL_DROP;
        }
    }
    VERDICT_PASS
}