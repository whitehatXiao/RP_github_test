# GitHub PR 测试项目

这是一个用于演示 GitHub Pull Request 和 Git 分支操作的测试项目。

## 项目结构

- `README.md` - 项目说明文档
- `src/` - 源代码目录
- `docs/` - 文档目录

## 常用 Git 操作

### 分支操作
```bash
# 创建并切换到新分支
git checkout -b feature/new-feature

# 查看所有分支
git branch -a

# 切换到主分支
git checkout main

# 合并分支
git merge feature/new-feature
```

### PR 操作
```bash
# 创建 PR
gh pr create --title "NOJIRA: 功能描述" --body "详细描述"

# 查看 PR 列表
gh pr list

# 合并 PR
gh pr merge <PR_NUMBER> --squash
```
