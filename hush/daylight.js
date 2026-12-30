'use strict';
// How much day there is, 0 (night) to 1 (day), worked out from the time alone. now: minutes since local midnight, fractions allowed.
function daylight(now, {day_starts, night_starts, fade_minutes}) {
  const minutes = t => { const [h, m] = t.split(':').map(Number); return h * 60 + m; }, since = t => ((now - minutes(t)) % 1440 + 1440) % 1440;
  const day = since(day_starts), night = since(night_starts), between = (minutes(night_starts) - minutes(day_starts) + 1440) % 1440 || 1440;
  const fade = Math.min(fade_minutes, between, 1440 - between || 1440), done = t => fade > 0 ? Math.min(1, t / fade) : 1;
  return day <= night ? done(day) : 1 - done(night);         // whichever change came last is the one that counts
}
const minutesNow = (d = new Date()) => d.getHours() * 60 + d.getMinutes() + d.getSeconds() / 60;
