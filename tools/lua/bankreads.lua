-- Log reads from the decompressed menu strip bank at 0x03001BB0 (6016 bytes) in a frame window.
-- --var FROM=10150 --var TO=10600
local from, to = FROM or 0, TO or 1e9
local seen = {}
emu.addMemoryCallback(function(addr, v)
  if L.frame < from or L.frame > to then return end
  local pc = L.pc()
  local k = pc * 0x10000000 + addr
  if seen[k] then return end
  seen[k] = true
  L.log(string.format("f%d pc=%08X addr=%08X off=%d val=%02X", L.frame, pc, addr, addr - 0x03001BB0, v or 0))
end, emu.callbackType.read, 0x1BB0, 0x1BB0 + 6015, emu.cpuType.gba, emu.memType.gbaIntWorkRam)
