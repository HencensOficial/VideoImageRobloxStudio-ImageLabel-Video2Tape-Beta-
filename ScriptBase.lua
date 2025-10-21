local imageLabel = script.Parent  -- o ImageLabel

-- Lista de IDs das spritesheets
local spriteSheets = {
	"rbxassetid://125934652632269", -- primeira spritesheet
	"rbxassetid://122949737084063", -- segunda spritesheet
	"rbxassetid://73323580507726",  -- terceira spritesheet (adicione quantas quiser)
	"rbxassetid://119395635889082"  --para adiconar mais tem que so copiar para proxima linha de baixo so que o umtimo "ID" Não pode ter "," so os anteriores a ele
}

local frameSize = 128             -- tamanho de cada quadro
local sheetWidth = 8              -- numero de colunas
local sheetHeight = 8             -- numero de linhas
local totalFrames = sheetWidth * sheetHeight
local fps = 12                    -- frames por segundo

-- define o tamanho de exibicao de cada frame
imageLabel.ImageRectSize = Vector2.new(frameSize, frameSize)

-- funcao que anima uma spritesheet
local function playSheet(sheetId)
	imageLabel.Image = sheetId
	for currentFrame = 0, totalFrames - 1 do
		local col = currentFrame % sheetWidth
		local row = math.floor(currentFrame / sheetWidth)
		imageLabel.ImageRectOffset = Vector2.new(col * frameSize, row * frameSize)
		task.wait(1 / fps)
	end
end

-- loop infinito entre as spritesheets
while true do
	for _, sheetId in ipairs(spriteSheets) do
		playSheet(sheetId)
	end
end
