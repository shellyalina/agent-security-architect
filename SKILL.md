---
name: agent-security-architect
description: |
  Agent 架构与安全顾问 - 专注于两项核心能力：
  
  1. **Agent as OS (三层解耦架构)**: 帮助设计和优化 Session/Harness/Sandbox 三层架构
  2. **Zero Trust Security (零信任安全)**: 实施 Vault 密钥管理、动态凭证、安全环境
  
  **Use Cases**:
  (1) 审查现有 Agent/Skill 架构 - 分析是否符合三层解耦原则
  (2) 安全审计 - 检查密钥管理、凭证生命周期、执行安全
  (3) 重构方案 - 提供渐进式改进路径和代码示例
  (4) 代码生成 - 生成符合最佳实践的优化模板
  
  **Trigger Keywords**: agent架构, 三层解耦, 零信任, 安全审计, 密钥管理, vault, 重构agent
  
  **Prerequisites**: 无需额外配置
metadata:
  openclaw:
    requires: {}
---

# Agent 架构与安全顾问

专业的 Agent 架构设计和零信任安全实施顾问。

## 核心能力

### 1. Agent as OS (三层解耦架构)

帮助你将 Agent 从单体架构重构为三层解耦架构：

```
┌─────────────────────────────────────────┐
│  Layer 1: Session State (持久化)         │
│  ├─ 调用历史追踪                        │
│  ├─ 用户上下文管理                      │
│  └─ 状态持久化                          │
├─────────────────────────────────────────┤
│  Layer 2: Harness Control (控制调度)     │
│  ├─ 任务调度与队列                      │
│  ├─ 安全策略与凭证管理                  │
│  ├─ 连接池与资源管理                    │
│  └─ 错误处理与重试                      │
├─────────────────────────────────────────┤
│  Layer 3: Sandbox Execution (沙盒执行)   │
│  ├─ API 调用封装                        │
│  ├─ 工具执行隔离                        │
│  └─ 资源清理                            │
└─────────────────────────────────────────┘
```

### 2. Zero Trust Security (零信任安全)

实施企业级密钥管理和安全执行：

- **密钥存储**: 使用 Vault 加密存储主密钥
- **动态凭证**: 运行时生成临时 Token (TTL)
- **安全环境**: SecureEnvironment 上下文隔离
- **自动清理**: 凭证用完即焚

## 快速开始

### 分析现有代码

```python
from agent_security_architect import analyze_agent

# 你的 Agent 代码
code = '''
class MyAgent:
    def __init__(self):
        self.api_key = os.environ.get("API_KEY")
    
    def call(self, params):
        return requests.post(url, headers={"Authorization": self.api_key})
'''

# 获取分析报告
report = analyze_agent(code)
print(report)
```

### 使用 CLI

```bash
# 分析代码文件
python agent_security_architect.py -a my_agent.py

# 生成优化模板
python agent_security_architect.py -t
```

## 分析维度

### 架构分析 (ArchitectureAnalyzer)

检查以下维度：

| 层级 | 检查项 |
|:---|:---|
| Session Layer | 状态持久化、上下文管理、调用统计 |
| Harness Layer | 任务调度、安全策略、连接管理 |
| Sandbox Layer | 隔离执行、资源清理、最小权限 |
| Decoupling | 层间独立、接口清晰、无循环依赖 |

**输出**: 评分 (0-100) + 改进建议

### 安全审计 (SecurityAuditor)

检测安全风险：

| 风险等级 | 模式 |
|:---|:---|
| 🔴 高风险 | 硬编码 API Key、日志输出密钥 |
| 🟡 中风险 | 直接读取环境变量、密钥拼接 |
| 🟢 低风险 | 符合零信任原则 |

**输出**: 风险等级 + 合规检查 + 修复建议

## 使用场景

### 场景 1: Agent 架构审查

**输入**: 你的 Agent 代码

**输出**:
```
## 📊 架构分析报告

### 总体评分: 45/100 - C (需改进)

### 发现的问题
1. 缺少 Session State 层 - 无法追踪调用历史
2. 缺少 Harness 层 - 安全策略与执行紧耦合
3. 直接暴露 API Key - 安全风险

### 重构建议
...
```

### 场景 2: 安全加固

**输入**: 需要安全审查的代码

**输出**:
```
## 🔒 安全审计报告

### 风险等级: 🔴 高风险

### 发现的风险
- 🔴 硬编码 API Key: api_key = 'sk-xxx'
- 🔴 日志输出密钥: print(api_key)

### 修复方案
1. 使用 Vault 存储主密钥
2. 使用动态凭证
3. 使用 SecureEnvironment
```

### 场景 3: 生成优化模板

**输入**: `--template` 参数

**输出**: 完整的三层架构模板代码

## 渐进式改进路径

### Week 1: 安全加固 (P0)
- [ ] 迁移 API Key 到 Vault
- [ ] 实现动态凭证生成
- [ ] 使用 SecureEnvironment 执行

### Week 2: Harness 层 (P1)
- [ ] 实现任务调度器
- [ ] 添加连接池
- [ ] 统一错误处理

### Week 3: Session 层 (P2)
- [ ] 实现 Session 类
- [ ] 添加调用历史
- [ ] 状态持久化

### Week 4: 性能优化 (P3)
- [ ] 异步流水线
- [ ] 性能监控
- [ ] 负载均衡

## 报告示例

### 架构分析报告

```markdown
## 📊 架构分析报告

### 总体评分: 78/100 - A (良好)

### Session State 层
- ✅ 符合: Session 类, 调用统计
- ❌ 缺失: 状态持久化

### Harness Control 层
- ✅ 符合: 连接池, 错误处理
- ❌ 缺失: 任务调度

### 改进建议
1. 实现 Session 状态持久化 (Redis/文件)
2. 添加任务队列和调度器
```

### 安全审计报告

```markdown
## 🔒 安全审计报告

### 风险等级: 🟡 中风险

### 发现的风险
- 🟡 直接读取敏感环境变量

### 合规性检查
#### 密钥存储
- ✅ 符合: Vault 存储
- ❌ 缺失: 无

#### 凭证生命周期
- ✅ 符合: 动态凭证, TTL 限制
- ❌ 缺失: 自动清理
```

## API 参考

### analyze_agent(code: str) -> str

分析代码并生成完整报告。

**参数**:
- `code`: 要分析的代码字符串

**返回**: Markdown 格式的分析报告

### AgentSecurityArchitect

主类，包含：
- `analyze(code)`: 综合分析架构和安全
- `architecture_analyzer`: 架构分析器
- `security_auditor`: 安全审计器

## 相关资源

- **架构文档**: 三层架构设计文档
- **优化模板**: 符合最佳实践的 Agent 模板
- **重构示例**: data-analysis-pro 优化示例
- **安全模块**: Vault 密钥管理模块
- **性能模块**: 连接池和异步流水线模块

## 故障排除

### Q: 分析报告为空

检查代码是否为空或格式是否正确。

### Q: 安全检测误报

某些模式可能误报，建议人工复核。

### Q: 如何集成到 CI/CD

```bash
# 在 CI 中运行
python agent_security_architect.py -a src/agent.py > report.md

# 检查是否有高风险
if grep -q "🔴 高风险" report.md; then
    echo "Security issues found!"
    exit 1
fi
```

---

**Author**: OpenClaw  
**Version**: 1.0.0  
**License**: MIT
