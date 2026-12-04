-- Log the first writes to a VRAM range in a frame window: --var FROM=10205 --var TO=10205 [--var MAX=8]
local from, to, max = FROM or 0, TO or 1e9, MAX or 8
local n = 0
L.on_write(0x06010000, 0x06017FFF, function(addr, v)
  if n >= max or L.frame < from or L.frame > to then return end
  n = n + 1
  L.log(string.format("f%d pc=%08X addr=%08X val=%02X", L.frame, L.pc(), addr, v or 0))
end)
