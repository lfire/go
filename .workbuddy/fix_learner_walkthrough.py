# -*- coding: utf-8 -*-
"""零基础学生走完全教程后的第一修复（全站通用层）。

1. 066 讲三处 `Preload(orders).Find(users)` 是错代码（裸标识符 + 漏 &），
   与同讲第 104 行的可运行写法 `Preload("Orders").Find(&users)` 不一致，学生照抄编译不过；
2. Exercise.vue 统一说明「参考实现是要点骨架」，覆盖 L6/L7 等讲次骨架式 solution；
3. 导学首页立一条通用约定：一讲里的多段 package main 各自独立、不要同目录，
   一处解决全站 114 讲「多段 main」的动手风险，不必逐讲重复。
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

FIXES = {
    "docs/server/orm.md": [
        ('code="var users []User\\nerr := db.WithContext(ctx).Preload(orders).Find(users).Error',
         'code="var users []User\\nerr := db.WithContext(ctx).Preload(\\"Orders\\").Find(&users).Error'),
        ('"code":"db.Find(users)\\nfor i := range users {\\ndb.Model(users[i]).Association(orders).Find(users[i].Orders)\\n}"',
         '"code":"db.Find(&users)\\nfor i := range users {\\n    db.Model(&users[i]).Association(\\"Orders\\").Find(&users[i].Orders)\\n}"'),
        ('solution="func listUsers(ctx context.Context, db *gorm.DB) ([]User, error) {\\nvar users []User\\n'
         'if err := db.WithContext(ctx).Preload(orders).Find(users).Error; err != nil {',
         'solution="func listUsers(ctx context.Context, db *gorm.DB) ([]User, error) {\\nvar users []User\\n'
         'if err := db.WithContext(ctx).Preload(\\"Orders\\").Find(&users).Error; err != nil {'),
    ],
    "docs/guide/index.md": [
        ("建议按顺序做完，别跳。环境相关的报错在这个阶段解决掉，后面 100 多讲才不会反复被打断。",
         "建议按顺序做完，别跳。环境相关的报错在这个阶段解决掉，后面 100 多讲才不会反复被打断。\n\n"
         "<Callout type=\"tip\" title=\"一讲里出现好几段代码，怎么保存？\" "
         "text=\"每讲的多段 package main 示例都是各自独立、可单独运行的完整程序。"
         "每次只把其中一段保存成 main.go（替换掉上一段的内容），或者给每段单独建一个目录；"
         "把多段同时留在同一目录，编译器会因为出现多个 main 函数而报 main redeclared。"
         "每讲末尾的配套示例工程已经按段拆成 demo-01、demo-02… 目录，照着它的结构跑最省事。\" />"),
    ],
    "docs/.vitepress/components/Exercise.vue": [
        ('        <div v-if="solution && showSolution">\n          <pre class="go-ex-solution">{{ code }}</pre>',
         '        <div v-if="solution && showSolution">\n'
         '          <p class="go-ex-solution-note">参考实现给出的是关键写法；少数讲次会沿用本讲代码里的变量名作为要点骨架，'
         '复制到空文件时请自行补齐 <code>package main</code>、<code>import</code> 与相关声明。</p>\n'
         '          <pre class="go-ex-solution">{{ code }}</pre>'),
    ],
    "docs/.vitepress/theme/custom.css": [
        (".go-ex-solution {",
         ".go-ex-solution-note {\n"
         "  margin: .7rem 0 0; font-size: 12.5px; line-height: 1.7;\n"
         "  color: var(--go-muted);\n"
         "}\n"
         ".go-ex-solution-note code {\n"
         "  padding: 1px 4px; border-radius: 4px; background: var(--go-soft); font-size: 12px;\n"
         "}\n"
         ".go-ex-solution {"),
    ],
}


def main():
    total, miss = 0, []
    for rel, pairs in FIXES.items():
        p = ROOT / rel
        s = p.read_text(encoding="utf-8")
        for old, new in pairs:
            if old in s:
                s = s.replace(old, new, 1)
                total += 1
            elif new in s:
                pass
            else:
                miss.append((rel, old[:72]))
        p.write_text(s, encoding="utf-8")
    print("学习者走查通用修复：%d 处完成" % total)
    for rel, old in miss:
        print("  ! 未命中 %s : %s" % (rel, old))


if __name__ == "__main__":
    main()
