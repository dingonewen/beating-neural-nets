# Research log

本文记录可复现的实验及准备工作。每次新增一条，保留失败和不确定结果，区分本地观察、上游归档数据以及尚未执行的实验。

## 2026-12-26 · 基线核对 · 已完成（静态检查）

**假设**　当前 checkout 可以作为固定起点，selected 源码及其 LFS 权重引用与 upstream 的 GPT-6.3 Astra 选定版本一致。

**方法**　核对本地 `HEAD` 与 upstream `main` 的 GitHub 对比结果。用 `sha256sum go/6.3/selected/solution.h` 实算源码哈希，用 `git show HEAD:go/6.3/selected/policy.bin` 读取 LFS 指针，并与 `go/6.3/lineage.csv` 第 300 轮对照。

**结果**　Upstream commit 为 `2ffb0dcc3ce5b7f5c1a43303b697fc2b8f2bfac7`。实算源码 SHA-256 为 `aa9800673b0643fc1445d5a0c08f0c16034bdacd94a379f6cbc08d6b27244aa6`。LFS 指针记录权重 SHA-256 为 `ea883da4839bded3da23e964e229970afcbc8655b65bc8b75e21fef4a2d73bec`，大小为 36,548,684 字节。两项均与 lineage 一致，实际权重文件尚待下载和校验。本机检查到 GCC 13.3、Make 4.3 和 Python 3.12.3，Git LFS 命令不可用。未编译、运行或测量棋力。

**结论**　已锁定源码和配套权重的身份。下一项实验是验证下载后的权重哈希，并在原版引擎上验证 GTP 落子合法性。

## 新实验模板

```markdown
## YYYY-MM-DD · 实验名称 · 状态

**假设**　预测会观察到什么，什么结果会推翻这个预测？

**方法**　记录 baseline 和对照、源码 commit 和本地 diff、policy SHA-256、构建环境及命令。注明 seeds、规则、局面或对手、development 或 held-out 划分、样本量、搜索及计算预算、判定指标。

**结果**　记录观察和测量值、实际 simulations、耗时与峰值内存（如有）、未完成的对局、样本量及不确定性。注明相关 SGF、trace 或日志的位置。

**结论**　说明结果是否支持假设、适用范围与限制，以及下一步检验。
```
