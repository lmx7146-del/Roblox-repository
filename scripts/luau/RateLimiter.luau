--!strict
-- Token bucket per key (usually a Player). Use one limiter for each remote.
local RateLimiter = {}
RateLimiter.__index = RateLimiter

function RateLimiter.new(perSecond: number, burst: number)
	assert(perSecond > 0 and burst >= 1, "perSecond must be above 0 and burst at least 1")
	return setmetatable({ rate = perSecond, burst = burst, buckets = {} :: { [any]: { tokens: number, at: number } } }, RateLimiter)
end

-- now: optional clock, for tests
function RateLimiter.allow(self: any, key: any, now: number?): boolean
	local t = now or os.clock()
	local bucket = self.buckets[key]
	if not bucket then
		bucket = { tokens = self.burst, at = t }
		self.buckets[key] = bucket
	end
	bucket.tokens = math.min(self.burst, bucket.tokens + (t - bucket.at) * self.rate)
	bucket.at = t
	if bucket.tokens < 1 then
		return false
	end
	bucket.tokens -= 1
	return true
end

-- Call from Players.PlayerRemoving, or the table keeps growing
function RateLimiter.forget(self: any, key: any)
	self.buckets[key] = nil
end

return RateLimiter
