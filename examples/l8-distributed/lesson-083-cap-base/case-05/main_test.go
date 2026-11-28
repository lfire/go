package main

import "testing"

// intersects 判断大小为 w 的写集合与大小为 r 的读集合是否必然相交（抽屉原理）。
func intersects(n, w, r int) bool { return w+r > n }

func TestQuorumIntersection(t *testing.T) {
	cases := []struct {
		name   string
		n, w, r int
		want   bool
	}{
		{"强一致", 3, 2, 2, true},
		{"弱一致", 3, 1, 1, false},
		{"五节点多数派", 5, 3, 3, true},
	}
	for _, c := range cases {
		t.Run(c.name, func(t *testing.T) {
			if got := intersects(c.n, c.w, c.r); got != c.want {
				t.Fatalf("N=%d W=%d R=%d: got %v, want %v", c.n, c.w, c.r, got, c.want)
			}
		})
	}
}
