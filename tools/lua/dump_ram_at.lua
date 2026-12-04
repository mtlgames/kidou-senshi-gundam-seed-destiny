-- Dump one memory range at one frame: --var FRAME=9517 --var LO=0x03001BB0 --var HI=0x03001C2F --var NAME=scratch
-- Writes <NAME>.bin next to the run's other output.
local frame, lo, hi, name = FRAME or 600, LO or 0x02000000, HI or 0x020000FF, NAME or "mem"
local mem = emu.memType.gbaMemory
local function rd(a) return string.char(emu.read(a, mem)) end
L.on_frame(function(f)
  if f ~= frame then return end
  local t = {}
  for a = lo, hi do t[#t + 1] = rd(a) end
  L.write_file(name .. ".bin", table.concat(t))
  L.log(string.format("dumped %s %08X-%08X at f%d", name, lo, hi, f))
end)
