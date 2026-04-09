# Examples - 使用示例

这个文件夹包含 `agent-security-architect` 的使用示例和模板。

---

## 📁 文件说明

| 文件 | 用途 |
|:---|:---|
| `demo.py` | 快速演示 - 展示如何分析好/坏代码示例 |
| `three_layer_template.py` | 三层架构模板 - 可直接使用的 Skill 模板 |

---

## 🚀 快速开始

### 1. 运行演示

```bash
python demo.py
```

输出：
- 演示 1: 分析不符合三层架构的代码
- 演示 2: 分析符合三层架构的代码
- 显示评分和安全审计结果

### 2. 使用模板创建新 Skill

```bash
# 复制模板
cp three_layer_template.py my_skill.py

# 修改配置
vim my_skill.py

# 运行测试
python my_skill.py
```

---

## 📖 模板结构

`three_layer_template.py` 包含：

```
OptimizedSkill (基类)
├── Session State 层    - SkillSession 类
├── Harness Control 层  - SkillHarness 类
└── Sandbox Execution 层 - SkillSandbox 类

MyAnalysisSkill (示例实现)
└── _do_execute() 方法 - 你的业务逻辑
```

---

## 🛠️ 自定义 Skill

### 步骤 1: 修改配置

```python
__META__ = {
    "name": "my-skill-name",
    "version": "1.0.0",
    "description": "描述你的 Skill",
    "api": {
        "provider": "your-provider",
        "base_url": "https://api.yourservice.com",
    },
    # ...
}
```

### 步骤 2: 实现业务逻辑

```python
class MySkill(OptimizedSkill):
    async def _do_execute(self, params: Dict) -> Any:
        # 你的代码
        result = await self.sandbox.call_api("endpoint", params)
        return result
```

### 步骤 3: 运行

```python
skill = MySkill()
await skill.initialize()
result = await skill.execute({"key": "value"})
```

---

## 📚 学习路径

1. **先运行 demo.py** - 了解什么是好/坏架构
2. **阅读 three_layer_template.py** - 学习三层架构实现
3. **创建你的第一个 Skill** - 基于模板修改
4. **使用 agent_security_architect.py 分析** - 检查你的代码

---

## 💡 提示

- 模板中的 `OPTIMIZED` 标志控制是否使用高级功能
- 如果没有安全/性能模块，会自动回退到基础模式
- 所有层都是可选的，可以逐步引入
