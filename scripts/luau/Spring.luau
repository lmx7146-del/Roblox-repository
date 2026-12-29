--!strict
-- Damped spring for numbers, Vector2 or Vector3. Exact solution, so any frame rate gives the same motion.
local Spring = {}
Spring.__index = Spring

-- speed: how fast it reacts. damping: 1 = no overshoot, below 1 = bounces.
function Spring.new(value: any, speed: number, damping: number)
	assert(speed > 0 and damping >= 0, "speed must be above 0 and damping at least 0")
	return setmetatable({ value = value, target = value, velocity = value * 0, speed = speed, damping = damping }, Spring)
end

function Spring.push(self: any, velocity: any)
	self.velocity += velocity
end

function Spring.step(self: any, dt: number): any
	local w, z = self.speed, self.damping
	local x, v = self.value - self.target, self.velocity
	local decay = math.exp(-z * w * dt)
	local c, s -- cosine-like and sine-like terms; s is divided by the damped frequency
	if math.abs(z - 1) < 1e-4 then
		c, s = 1, dt
	elseif z < 1 then
		local f = w * math.sqrt(1 - z * z)
		c, s = math.cos(f * dt), math.sin(f * dt) / f
	else
		local f = w * math.sqrt(z * z - 1)
		c, s = math.cosh(f * dt), math.sinh(f * dt) / f
	end
	self.value = self.target + (x * c + (v + x * (z * w)) * s) * decay
	self.velocity = (v * c - (v * (z * w) + x * (w * w)) * s) * decay
	return self.value
end

return Spring
