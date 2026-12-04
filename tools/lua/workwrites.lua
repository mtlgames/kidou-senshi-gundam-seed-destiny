-- Log writes to one work-RAM range through the correct GBA memory type.
-- --var LO=0x0203F9AA --var HI=0x0203F9AD [--var EXT=1] [--var FROM=0 --var TO=99999]
-- EXT=1 hooks EWRAM (default IWRAM).
local lo, hi = LO or 0x1BB0, HI or 0x1C2F
local from, to = FROM or 0, TO or 1e9
local mt = EXT and emu.memType.gbaExtWorkRam or emu.memType.gbaIntWorkRam
emu.addMemoryCallback(function(addr, v)
  if L.frame < from or L.frame > to then return end
  L.log(string.format("f%d pc=%08X addr=%08X val=%02X", L.frame, L.pc(), addr, v or 0))
end, emu.callbackType.write, lo, hi, emu.cpuType.gba, mt)
