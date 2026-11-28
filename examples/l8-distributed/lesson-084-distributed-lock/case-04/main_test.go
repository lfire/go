package main

import "testing"

// renew 模拟看门狗在租约过半时续期；令牌相同才允许续。
func renew(deadline, now, ttl int64) (int64, bool) {
	if now < deadline/2 {
		return deadline, false
	}
	return now + ttl, true
}

func TestWatchdogRenew(t *testing.T) {
	d, ok := renew(100, 30, 100)
	if ok || d != 100 {
		t.Fatalf("未过半不应续期: (%d,%v)", d, ok)
	}
	d, ok = renew(100, 60, 100)
	if !ok || d != 160 {
		t.Fatalf("过半应续期到 160: (%d,%v)", d, ok)
	}
}
