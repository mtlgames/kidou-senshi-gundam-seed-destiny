-- Log the first frame when IWRAM 0x03001BB0 starts with a marker: --var MARK=BBBBBBBB (hex bytes)
local mem = emu.memType.gbaMemory
local mark = MARK or "BBBBBBBB"
local done = false
L.on_frame(function(f)
  if done then return end
  local s = ""
  for i = 0, #mark / 2 - 1 do
    s = s .. string.format("%02X", emu.read(0x03001BB0 + i, mem))
  end
  if s == mark then
    done = true
    L.log(string.format("marker %s at f%d", mark, f))
  end
end)
