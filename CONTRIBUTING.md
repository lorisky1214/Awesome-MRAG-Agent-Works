# 贡献指南

感谢您对 Awesome MRAG Agent Works 的关注！我们欢迎任何形式的贡献。

## 如何贡献

### 添加新论文

如果您发现了重要的 MRAG Agent 相关论文，请按照以下格式添加：

```markdown
#### 论文标题
**📅 日期**: YYYY 年 MM 月 | **🏛️ 会议**: 会议名称 | **arXiv**: [论文编号](链接)

**作者**: 作者名单

**代码**: [GitHub](链接)（如果有）

**核心贡献**:
- 贡献点 1
- 贡献点 2
- 贡献点 3

**创新点**: 为什么这篇论文重要或有创新性
```

### 论文收录标准

论文需要满足以下条件之一：

1. **顶会顶刊发表**:
   - AI/ML: NeurIPS, ICML, ICLR, AAAI, IJCAI
   - NLP: ACL, EMNLP, NAACL, COLING
   - CV: CVPR, ICCV, ECCV
   - 顶刊: JMLR, TPAMI, AIJ 等

2. **高影响力 arXiv 论文**:
   - 引用数 > 100（发表 1 年内）
   - 引用数 > 500（发表 1 年以上）
   - 或者是重要机构（OpenAI, DeepMind, Google, Meta 等）的重要工作

3. **创新性工作**:
   - 提出全新的问题或方向
   - 显著优于现有方法
   - 引入重要的数据集或基准

### 添加开源项目

开源项目需要满足：

1. **活跃维护**: 最近 6 个月内有更新
2. **文档完善**: 有清晰的 README 和使用说明
3. **相关性强**: 与 MRAG Agent 领域直接相关
4. **质量保证**:
   - GitHub Stars > 100（成熟项目）
   - 或者是新兴但高质量的项目

格式：

```markdown
### 项目名称
- **简介**: 项目的简短描述
- **链接**: [GitHub](链接)
- **特点**: 主要特性和优势
- **Stars**: ⭐ 数量
```

### 添加数据集或基准

数据集需要：

1. **公开可用**: 可以免费或注册后获取
2. **质量保证**: 有论文支持或被广泛使用
3. **相关性**: 与 MRAG Agent 任务相关

格式：

```markdown
| 数据集名称 | 类型 | 规模 | 特点 | 论文链接 |
|-----------|------|------|------|---------|
| 名称 | 类型 | 数量 | 描述 | [arXiv](链接) |
```

## Pull Request 流程

1. **Fork 仓库**
   ```bash
   # 点击 GitHub 上的 Fork 按钮
   ```

2. **克隆您的 Fork**
   ```bash
   git clone https://github.com/YOUR_USERNAME/Awesome-MRAG-Agent-Works.git
   cd Awesome-MRAG-Agent-Works
   ```

3. **创建分支**
   ```bash
   git checkout -b add-paper-name
   # 或
   git checkout -b add-project-name
   ```

4. **进行修改**
   - 按照格式添加内容
   - 确保 Markdown 格式正确
   - 检查链接有效性

5. **提交更改**
   ```bash
   git add .
   git commit -m "Add: [论文/项目名称]"
   ```

6. **推送到您的 Fork**
   ```bash
   git push origin add-paper-name
   ```

7. **创建 Pull Request**
   - 在 GitHub 上打开 Pull Request
   - 填写清晰的标题和描述
   - 等待 Review

## 提交信息规范

请使用以下格式的提交信息：

- `Add: 添加新内容` - 添加论文、项目等
- `Update: 更新内容` - 更新已有信息
- `Fix: 修复问题` - 修复错误、失效链接等
- `Docs: 文档更新` - 更新说明文档
- `Style: 格式调整` - Markdown 格式调整

示例：
```
Add: CogPlanner (ICLR 2025) - Agentic MRAG with Planning
```

## 内容审核标准

Pull Request 将根据以下标准审核：

### 必须满足
- [ ] 内容与 MRAG Agent 领域相关
- [ ] 遵循格式规范
- [ ] 链接有效且正确
- [ ] 没有重复内容
- [ ] 没有明显的拼写或语法错误

### 论文类 PR
- [ ] 提供 arXiv 链接或会议链接
- [ ] 包含作者信息
- [ ] 简要说明核心贡献
- [ ] 符合收录标准

### 项目类 PR
- [ ] 提供 GitHub 或官网链接
- [ ] 项目在积极维护
- [ ] 有基本的文档说明

## 内容质量指南

### 好的描述示例 ✅

```markdown
#### CogPlanner: Unveiling the Potential of Agentic MRAG with Planning
**📅 日期**: 2025 年 1 月 | **arXiv**: [2501.15470](https://arxiv.org/abs/2501.15470)

**核心贡献**:
- 提出 MRAG Planning 任务，首次系统化研究规划在 MRAG 中的作用
- CogPlanner 框架受人类认知过程启发，实现迭代式查询重构
- 引入 CogBench 基准，用于评估 MRAG 规划能力

**创新点**: 将认知科学与 Agent 技术结合，为 MRAG 提供了新的研究方向。
```

### 不好的描述示例 ❌

```markdown
#### 一个很好的论文
这篇论文很好，解决了一些问题。
链接: http://example.com
```

## 问题反馈

如果您发现以下问题，请提交 Issue：

- 失效的链接
- 错误的信息
- 格式问题
- 重复内容
- 内容过时

Issue 格式：

```
标题: [类型] 简短描述
类型: Bug / 建议 / 问题

内容:
- 具体描述
- 相关链接（如果有）
- 建议的修改方案（如果有）
```

## 行为准则

参与本项目的所有贡献者应该：

- **尊重他人**: 友善、专业的交流
- **保持客观**: 基于事实的评价和讨论
- **避免争议**: 专注于技术和学术内容
- **遵守版权**: 尊重原作者的知识产权

## 维护者

当前维护者：

- @lorisky1214

如有任何问题，欢迎通过 Issue 或 Discussion 联系。

## 感谢贡献者

感谢所有为本项目做出贡献的研究者和开发者！

<!-- 贡献者列表将自动生成 -->

---

**再次感谢您的贡献！**
