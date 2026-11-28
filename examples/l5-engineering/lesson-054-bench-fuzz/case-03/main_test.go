// join_bench_test.go —— 两个实现并排跑，供 benchstat 对比
package join

import (
	"strings"
	"testing"
)

// 包级 sink：写进它编译器才无法证明结果没人用；_ = 会被 DCE 消除。
var sink string

// JoinPlus 用 += 拼接，每次循环都产生新字符串。
func JoinPlus(parts []string) string {
	s := ""
	for _, p := range parts {
		s += p + "-"
	}
	return s
}

// JoinBuilder 用 strings.Builder，复用底层缓冲。
func JoinBuilder(parts []string) string {
	var b strings.Builder
	for _, p := range parts {
		b.WriteString(p)
		b.WriteByte('-')
	}
	return b.String()
}

func BenchmarkJoinPlus(b *testing.B) {
	parts := []string{"go", "test", "bench"}
	b.ReportAllocs()
	for i := 0; i < b.N; i++ {
		sink = JoinPlus(parts)
	}
}

func BenchmarkJoinBuilder(b *testing.B) {
	parts := []string{"go", "test", "bench"}
	b.ReportAllocs()
	for i := 0; i < b.N; i++ {
		sink = JoinBuilder(parts)
	}
}
