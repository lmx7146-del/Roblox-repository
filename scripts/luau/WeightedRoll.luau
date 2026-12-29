--!strict
-- Random choice by weight. Roll on the server only.
local WeightedRoll = {}

export type Entry = { name: string, weight: number }

local function total(entries: { Entry }): number
	local sum = 0
	for _, entry in entries do
		assert(entry.weight >= 0 and entry.weight < math.huge, "weight must be a finite number, 0 or more")
		sum += entry.weight
	end
	assert(sum > 0, "at least one weight must be above 0")
	return sum
end

-- unit: a number from 0 up to 1, such as Random.new():NextNumber()
function WeightedRoll.pick(entries: { Entry }, unit: number): string
	local left = unit * total(entries)
	local last = ""
	for _, entry in entries do
		if entry.weight > 0 then
			last = entry.name
			left -= entry.weight
			if left < 0 then
				return last
			end
		end
	end
	return last -- rounding, or unit was exactly 1
end

-- The real percentages, to show to players
function WeightedRoll.odds(entries: { Entry }): { [string]: number }
	local sum, result = total(entries), {}
	for _, entry in entries do
		result[entry.name] = (result[entry.name] or 0) + entry.weight / sum * 100
	end
	return result
end

return WeightedRoll
