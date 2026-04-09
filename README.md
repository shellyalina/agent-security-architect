# Agent 架构与安全顾问

**Agent Architecture & Security Consultant**

帮助开发者和团队设计和优化 Agent 系统的专业工具。

---

## 🎯 核心能力

### 1. Agent as OS (三层解耦架构分析)

分析你的 Agent 是否符合三层架构：

```
┌─────────────────────────────────────────┐
│  Layer 1: Session State (持久化)         │
│  └─ 调用历史、用户上下文、状态管理        │
├─────────────────────────────────────────┤
│  Layer 2: Harness Control (控制调度)     │
│  └─ 任务调度、安全策略、连接池           │
├─────────────────────────────────────────┤
│  Layer 3: Sandbox Execution (沙盒执行)   │
│  └─ API 调用、工具执行、资源隔离         │
└─────────────────────────────────────────┘
```

### 2. Zero Trust Security (零信任安全审计)

检查密钥管理和安全合规：

- 🔑 **密钥存储**: Vault 加密 vs 硬编码
- ⏱️ **凭证生命周期**: 动态 Token vs 永久 Key
- 🛡️ **执行安全**: 安全环境 vs 直接暴露

---

## 🚀 快速开始

### 方法 1: 分析代码文件

```bash
cd /path/to/agent-security-architect

python3 agent_security_architect.py -a /path/to/your/agent.py
```

### 方法 2: Python API

```python
import sys
# sys.path.insert(0, '/path/to/your/openclaw/workspace')

from agent_security_architect import analyze_agent

# 你的代码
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

### 方法 3: 运行演示

```bash
# 快速演示
cd examples
python3 demo.py

# 查看模板
cat three_layer_template.py
```

### 方法 4: 使用模板创建新 Skill

```bash
# 复制模板
cd examples
cp three_layer_template.py ../my_skill.py
cd ..

# 修改并运行
python3 my_skill.py
```

---

## 📁 文件结构

### 架构分析报告

```
## 📊 架构分析报告

### 总体评分: 78/100 - A (良好)

### 各层分析
#### 1. Session State 层
- ✅ 符合: Session 类, 调用统计
- ❌ 缺失: 状态持久化

#### 2. Harness Control 层
- ✅ 符合: 连接池, 错误处理
- ❌ 缺失: 任务调度
```

### 安全审计报告

```
## 🔒 安全审计报告

### 风险等级: 🟡 中风险

### 发现的风险
- 🟡 直接读取敏感环境变量

### 合规性检查
#### 密钥存储
- ❌ 缺失: Vault 存储
```

---

## 🛠️ 如何使用结果

### 场景 1: 发现架构问题

**报告**: "总体评分: 45/100 - C (需改进)"

**行动**:
1. 查看各层 ❌ 缺失项
2. 参考 `skills/optimized-skill-template/` 的模板
3. 按渐进式路径重构

### 场景 2: 发现安全问题

**报告**: "风险等级: 🔴 高风险"

**立即修复**:
```python
# 修改前
self.api_key = "sk-xxx"  # 硬编码

# 修改后
# 根据你的环境导入安全模块
# from your_security_module import SimpleVault, SecureEnvironment
vault = SimpleVault()
creds = vault.create_dynamic_secret('provider', ttl=3600)
with SecureEnvironment(creds):
    # 安全执行
```

### 场景 3: 生成优化模板

```bash
python3 agent_security_architect.py -t
```

---

## 📋 渐进式改进路径

### Week 1: 安全加固 (P0)
- [ ] 迁移 API Key 到 Vault
- [ ] 实现动态凭证生成
- [ ] 使用 SecureEnvironment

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

---

## 📁 文件结构

```
agent-security-architect/
├── agent_security_architect.py  # 核心分析工具
├── README.md                    # 本文档
├── SKILL.md                     # 完整 Skill 文档
├── _meta.json                   # Skill 元数据
└── examples/                    # 示例和模板
    ├── README.md                # 示例说明
    ├── demo.py                  # 快速演示
    └── three_layer_template.py  # 三层架构模板
```

---

## 📚 相关资源

| 资源 | 说明 |
|:---|:---|
| **架构文档** | 三层架构设计文档 |
| **优化模板** | 符合最佳实践的 Agent 模板 |
| **重构示例** | data-analysis-pro 优化示例 |
| **安全模块** | Vault 密钥管理模块 |
| **性能模块** | 连接池和异步流水线模块 |

---

## 💡 示例工作流程

### 步骤 1: 分析现有代码

```bash
python3 agent_security_architect.py -a my_old_agent.py > report.md
cat report.md
```

### 步骤 2: 查看评分和建议

关注：
- 总体评分 (目标 > 80)
- 风险等级 (目标 🟢)
- 改进建议中的优先级

### 步骤 3: 参考模板重构

```bash
# 使用模板
cd examples
cp three_layer_template.py ../my_new_agent.py
cd ..

# 根据你的业务逻辑修改
vim my_new_agent.py
```

### 步骤 4: 验证改进

```bash
# 再次分析
python3 agent_security_architect.py -a my_new_agent.py

# 对比前后改进
```

---

## 🔧 故障排除

### Q: 分析报告为空

确保代码字符串不为空，且包含实际的类定义。

### Q: 导入错误

```python
import sys
# 根据你的实际安装路径修改
# sys.path.insert(0, '/path/to/your/workspace')
```

### Q: 如何集成到 CI/CD

```bash
# 在 CI 中自动检查
python3 agent_security_architect.py -a src/agent.py > report.md

# 如果有高风险，阻止部署
if grep -q "🔴 高风险" report.md; then
    echo "Security issues found! Block deployment."
    exit 1
fi
```

---

## 📞 联系方式

如有问题或建议，请联系 OpenClaw 团队。

**Author**: OpenClaw  
**Version**: 1.0.0  
**License**: MIT
