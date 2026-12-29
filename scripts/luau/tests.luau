local Spring = require(script.Parent.Spring)
local WeightedRoll = require(script.Parent.WeightedRoll)
local RateLimiter = require(script.Parent.RateLimiter)

for _, damping in { 0.4, 1, 2 } do
	local slow, fast = Spring.new(0, 8, damping), Spring.new(0, 8, damping)
	slow.target, fast.target = 1, 1
	for _ = 1, 30 do slow:step(1 / 30) end
	for _ = 1, 240 do fast:step(1 / 240) end
	assert(math.abs(slow.value - fast.value) < 1e-6, "spring depends on the frame rate")
	for _ = 1, 300 do slow:step(1 / 30) end
	assert(math.abs(slow.value - 1) < 1e-3, "spring does not reach its target")
end

local list = { { name = "Common", weight = 75 }, { name = "Never", weight = 0 }, { name = "Rare", weight = 25 } }
assert(WeightedRoll.pick(list, 0) == "Common")
assert(WeightedRoll.pick(list, 0.7499) == "Common")
assert(WeightedRoll.pick(list, 0.75) == "Rare")
assert(WeightedRoll.pick(list, 1) == "Rare")
assert(WeightedRoll.odds(list).Rare == 25)
assert(not pcall(WeightedRoll.pick, {}, 0.5), "an empty list must fail")

local limiter = RateLimiter.new(2, 3)
for _ = 1, 3 do assert(limiter:allow("a", 0)) end
assert(not limiter:allow("a", 0))
assert(limiter:allow("b", 0), "keys must be independent")
assert(limiter:allow("a", 0.5))
assert(not limiter:allow("a", 0.5))
limiter:forget("a")
assert(limiter:allow("a", 0.5))

print("all tests passed")
return true
