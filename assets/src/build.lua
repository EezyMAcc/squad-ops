-- Builds a layered .aseprite file from a text description written by gen.py.
-- Format: line 1 "w h"; line 2 "k=RRGGBBAA ..." palette; then blocks of
-- "LAYER <name>" followed by h rows of w characters ("." is transparent).
local data = app.params["data"]
local out = app.params["out"]

local lines = {}
for line in io.lines(data) do lines[#lines + 1] = line end

local w, h = lines[1]:match("(%d+) (%d+)")
w, h = tonumber(w), tonumber(h)

local pal, order = {}, {}
for k, hex in lines[2]:gmatch("(%S)=(%x+)") do
  local c = Color{ r = tonumber(hex:sub(1, 2), 16), g = tonumber(hex:sub(3, 4), 16),
                   b = tonumber(hex:sub(5, 6), 16), a = tonumber(hex:sub(7, 8), 16) }
  pal[k] = app.pixelColor.rgba(c.red, c.green, c.blue, c.alpha)
  order[#order + 1] = c
end

local spr = Sprite(w, h, ColorMode.RGB)
local first = spr.layers[1]
local i, n = 3, 0
while i <= #lines do
  local name = lines[i]:match("^LAYER (.+)$")
  local img = Image(w, h, ColorMode.RGB)
  for y = 0, h - 1 do
    local row = lines[i + 1 + y]
    for x = 0, w - 1 do
      local ch = row:sub(x + 1, x + 1)
      if pal[ch] then img:drawPixel(x, y, pal[ch]) end
    end
  end
  local layer = (n == 0) and first or spr:newLayer()
  layer.name = name
  spr:newCel(layer, 1, img, Point(0, 0))
  n = n + 1
  i = i + 1 + h
end

local p = Palette(#order)
for j, c in ipairs(order) do p:setColor(j - 1, c) end
spr:setPalette(p)
spr:saveAs(out)
