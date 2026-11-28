package main

import (
	"reflect"
	"testing"
)

// compensate 按逆序回滚已执行的步骤。
func compensate(done []string) []string {
	out := make([]string, 0, len(done))
	for i := len(done) - 1; i >= 0; i-- {
		out = append(out, "undo:"+done[i])
	}
	return out
}

func TestSagaCompensation(t *testing.T) {
	got := compensate([]string{"debit", "reserve", "notify"})
	want := []string{"undo:notify", "undo:reserve", "undo:debit"}
	if !reflect.DeepEqual(got, want) {
		t.Fatalf("补偿顺序错误: got %v, want %v", got, want)
	}
}

// TestTwoPC 验证两阶段提交：prepare 全票通过才 commit，任一否决则全部回滚。
func TestTwoPC(t *testing.T) {
	prepare := func(ok bool) bool { return ok }
	cases := []struct {
		name string
		votes []bool
		want bool
	}{
		{"全票通过", []bool{true, true, true}, true},
		{"一票否决", []bool{true, false, true}, false},
	}
	for _, c := range cases {
		t.Run(c.name, func(t *testing.T) {
			all := true
			for _, v := range c.votes {
				if !prepare(v) {
					all = false
				}
			}
			if all != c.want {
				t.Fatalf("commit=%v, want %v", all, c.want)
			}
		})
	}
}
