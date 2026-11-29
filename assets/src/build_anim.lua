-- Builds a layered, animated .aseprite file from a text description written by squad.py.
-- Format: line 1 "w h frames ms"; line 2 "k=RRGGBBAA ..." palette; then blocks of
-- "CEL <layer> <frame>" followed by h rows of w characters ("." is transparent).
local data = app.params["data"]
local out = app.params["out"]

local lines = {}
for line in io.lines(data) do lines[#lines + 1] = line end

local w, h, nframes, ms = lines[1]:match("(%d+) (%d+) (%d+) (%d+)")
w, h, nframes, ms = tonumber(w), tonumber(h), tonumber(nframes), tonumber(ms)

local pal, order = {}, {}
for k, hex in lines[2]:gmatch("(%S)=(%x+)") do
  local c = Color{ r = tonumber(hex:sub(1, 2), 16), g = tonumber(hex:sub(3, 4), 16),
                   b = tonumber(hex:sub(5, 6), 16), a = tonumber(hex:sub(7, 8), 16) }
  pal[k] = app.pixelColor.rgba(c.red, c.green, c.blue, c.alpha)
  order[#order + 1] = c
end

local spr = Sprite(w, h, ColorMode.RGB)
for _ = 2, nframes do spr:newEmptyFrame() end
for _, fr in ipairs(spr.frames) do fr.duration = ms / 1000 end

local layers, first = {}, spr.layers[1]
local i = 3
while i <= #lines do
  local name, frame = lines[i]:match("^CEL (%S+) (%d+)$")
  frame = tonumber(frame)
  local layer = layers[name]
  if not layer then
    layer = first or spr:newLayer()
    first = nil
    layer.name = name
    layers[name] = layer
  end
  local img = Image(w, h, ColorMode.RGB)
  local any = false
  for y = 0, h - 1 do
    local row = lines[i + 1 + y]
    for x = 0, w - 1 do
      local ch = row:sub(x + 1, x + 1)
      if pal[ch] then img:drawPixel(x, y, pal[ch]); any = true end
    end
  end
  if any then spr:newCel(layer, frame, img, Point(0, 0)) end
  i = i + 1 + h
end

local p = Palette(#order)
for j, c in ipairs(order) do p:setColor(j - 1, c) end
spr:setPalette(p)
spr:saveAs(out)
