-- Log calls to the IWRAM Le decompressor entry 0x03005C10 with r0/r1/r2, windowed to frames.
-- --var FROM=9300 --var TO=9450
local from, to = FROM or 0, TO or 1e9
L.on_exec(0x03005C10, 0x03005C10, function()
  if L.frame < from or L.frame > to then return end
  local s = emu.getState()
  L.log(string.format("f%d src=%08X dst=%08X size=%08X lr=%08X", L.frame,
    s["cpu.r0"] or 0, s["cpu.r1"] or 0, s["cpu.r2"] or 0, s["cpu.r14"] or 0))
end)
