# Research log

本文记录可复现的实验及准备工作。每次新增一条，保留失败和不确定结果，区分本地观察、上游归档数据以及尚未执行的实验。

## 2026-12-26 · 基线核对 · 已完成（静态检查）

**假设**　当前 checkout 可以作为固定起点，selected 源码及其 LFS 权重引用与 upstream 的 GPT-6.3 Astra 选定版本一致。

**方法**　核对本地 `HEAD` 与 upstream `main` 的 GitHub 对比结果。用 `sha256sum go/6.3/selected/solution.h` 实算源码哈希，用 `git show HEAD:go/6.3/selected/policy.bin` 读取 LFS 指针，并与 `go/6.3/lineage.csv` 第 300 轮对照。

**结果**　Upstream commit 为 `2ffb0dcc3ce5b7f5c1a43303b697fc2b8f2bfac7`。实算源码 SHA-256 为 `aa9800673b0643fc1445d5a0c08f0c16034bdacd94a379f6cbc08d6b27244aa6`。LFS 指针记录权重 SHA-256 为 `ea883da4839bded3da23e964e229970afcbc8655b65bc8b75e21fef4a2d73bec`，大小为 36,548,684 字节。两项均与 lineage 一致，实际权重文件尚待下载和校验。本机检查到 GCC 13.3、Make 4.3 和 Python 3.12.3，Git LFS 命令不可用。未编译、运行或测量棋力。

**结论**　已锁定源码和配套权重的身份。下一项实验是验证下载后的权重哈希，并在原版引擎上验证 GTP 落子合法性。

## 2026-12-26 · 基线权重下载与完整性校验 · 已完成

**假设**　通过 fork 的 Git LFS 只下载 selected policy，即可拿到与基线 LFS 指针完全一致的权重文件。

**方法**　在 WSL 从 Ubuntu 官方软件源下载并解包 Git LFS 3.4.1，安装到用户的 `~/.local/bin`。用 `git lfs pull --include='go/6.3/selected/policy.bin' --exclude='' origin` 拉取目标对象，初始化仓库的 LFS 配置后用 `git lfs checkout go/6.3/selected/policy.bin` 检出文件，并用 `sha256sum -c` 校验。

**结果**　实际文件为 36,548,684 字节，SHA-256 与 `AGENTS.md` 中记录的基线一致，校验通过。只检出了一个 LFS 对象。

**结论**　当前 checkout 已具备经过完整性校验的基线权重。引擎的权重加载和 GTP 合法落子留待 smoke test 验证。

## 2026-12-26 · Sabaki 对弈与 SGF 导出 · 已完成

**假设**　独立的 GTP adapter 可以让 Sabaki 驱动原版 Skill19，完成落子、pass 和 SGF 保存。

**方法**　使用 Linux 版 Sabaki 0.60.3、已校验的基线权重和 `research/sabaki_gtp.py --seed 17 --visits 256`。设置 19 路和 7.5 贴目，在测试窗口把引擎设为白方，黑方下 D4，保存 SGF 后再测试黑方 pass。另用带命令 ID 的 GTP 请求验证握手和已占点拒绝。

**结果**　Sabaki 的测试棋谱记录黑 D4、白 D16。黑方 pass 后，白方应在 Q16。GTP 已占点测试返回 `occupied`，引擎随后仍可正常应手。Sabaki 成功保存并重新打开测试 SGF。

**结论**　原版引擎已能通过 Sabaki 执行基本对弈并保存棋谱。可以开始人工对弈并记录值得复盘的着手。

## 新实验模板

```markdown
## YYYY-MM-DD · 实验名称 · 状态

**假设**　预测会观察到什么，什么结果会推翻这个预测？

**方法**　记录 baseline 和对照、源码 commit 和本地 diff、policy SHA-256、构建环境及命令。注明 seeds、规则、局面或对手、development 或 held-out 划分、样本量、搜索及计算预算、判定指标。

**结果**　记录观察和测量值、实际 simulations、耗时与峰值内存（如有）、未完成的对局、样本量及不确定性。注明相关 SGF、trace 或日志的位置。

**结论**　说明结果是否支持假设、适用范围与限制，以及下一步检验。
```
