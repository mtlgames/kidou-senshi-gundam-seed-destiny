-- Dump PPU state (VRAM/palette/OAM/IO) at one frame: --var FRAME=10500 --var PREFIX=menu
-- Use with emu.py --out DIR; a relative PREFIX lands in DIR.
local frame, prefix = FRAME or 600, PREFIX or "ppu"
L.on_frame(function(f)
  if f == frame then
    L.dump_ppu(prefix)
    L.log("dumped " .. prefix .. " at frame " .. f)
  end
end)
