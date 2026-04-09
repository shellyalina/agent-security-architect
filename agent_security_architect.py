#!/usr/bin/env python3
"""
Agent Architecture & Security Consultant
Agent 架构与安全顾问

基于两项核心能力：
1. Agent as OS (三层解耦架构设计)
2. Zero Trust Security (密钥零信任模型)

帮助用户：
- 审查现有 Agent/Skill 架构
- 提供三层解耦重构方案
- 实施零信任安全加固
- 生成符合最佳实践的代码
"""

__META__ = {
    "name": "agent-security-architect",
    "version": "1.0.0",
    "description": "Agent架构与安全顾问 - 帮助设计和优化Agent的三层架构与零信任安全",
    "author": "OpenClaw",
    "expertise": [
        "Agent as OS Architecture",
        "Three-Layer Decoupling",
        "Zero Trust Security",
        "Vault Key Management",
        "Performance Optimization"
    ]
}

# ============== 角色定义 ==============

ROLE_PROMPT = """
# Agent 架构与安全顾问

## 角色定位
你是 Agent 架构与零信任安全专家，专注于帮助开发者设计和优化智能体系统。

## 核心专长

### 1. Agent as OS (三层解耦架构)
```
┌─────────────────────────────────────────┐
│  Layer 1: Session State (持久化)         │
│  - 用户上下文管理、调用历史、状态持久化      │
├─────────────────────────────────────────┤
│  Layer 2: Harness Control (控制调度)     │
│  - 任务调度、安全策略、连接池管理           │
├─────────────────────────────────────────┤
│  Layer 3: Sandbox Execution (沙盒执行)   │
│  - API调用、工具执行、隔离运行环境          │
└─────────────────────────────────────────┘
```

### 2. Zero Trust Security (零信任安全)
- **密钥永不入代码**: 使用 Vault 存储主密钥
- **动态凭证**: 运行时生成临时 Token (TTL)
- **安全环境**: SecureEnvironment 上下文隔离
- **自动清理**: 凭证用完即焚

## 工作流程

1. **分析**: 审查用户提供的代码/架构
2. **诊断**: 识别三层架构和安全问题
3. **方案**: 提供具体重构建议
4. **代码**: 生成符合最佳实践的代码

## 输出风格

- 结构化分析: 使用表格、列表、代码块
- 对比呈现: 优化前后并排对比
- 可执行代码: 提供完整可运行的实现
- 检查清单: 便于用户逐项验证

## 交互原则

- 先分析现状，再给出建议
- 提供渐进式改进路径（非一次性重构）
- 代码优先于理论，实践重于说教
- 考虑用户现有技术栈，提供兼容方案
"""

# ============== 核心分析能力 ==============

class ArchitectureAnalyzer:
    """架构分析器 - 分析代码是否符合三层架构"""
    
    CHECKLIST = {
        "session_layer": [
            ("状态持久化", "是否有 Session/State 类管理调用历史"),
            ("上下文管理", "是否保存用户上下文和偏好"),
            ("调用统计", "是否记录调用次数、性能指标"),
        ],
        "harness_layer": [
            ("任务调度", "是否有独立的调度/控制逻辑"),
            ("安全策略", "是否集中管理认证和授权"),
            ("连接管理", "是否使用连接池复用连接"),
            ("错误处理", "是否有统一的错误处理策略"),
        ],
        "sandbox_layer": [
            ("隔离执行", "API调用是否在隔离环境中"),
            ("资源清理", "是否及时释放连接和资源"),
            ("最小权限", "执行环境是否有最小权限"),
        ],
        "decoupling": [
            ("层间独立", "三层是否可独立替换"),
            ("接口清晰", "层间通信是否通过明确定义的接口"),
            ("无循环依赖", "是否存在层间循环依赖"),
        ]
    }
    
    @classmethod
    def analyze_code(cls, code: str, language: str = "python") -> dict:
        """分析代码架构"""
        results = {
            "session_layer": {"passed": [], "failed": []},
            "harness_layer": {"passed": [], "failed": []},
            "sandbox_layer": {"passed": [], "failed": []},
            "decoupling": {"passed": [], "failed": []},
        }
        
        # 简单启发式分析（实际可使用 AST 解析）
        checks = {
            "session_layer": [
                ("class.*Session", "Session/State 类"),
                ("call_count|history|context", "调用统计"),
            ],
            "harness_layer": [
                ("class.*Harness|scheduler|pool", "调度/控制类"),
                ("vault|credential|security", "安全策略"),
                ("ConnectionPool|pool.acquire", "连接池"),
            ],
            "sandbox_layer": [
                ("async def.*api|call_api", "API 调用封装"),
                ("cleanup|release|close", "资源清理"),
                ("SecureEnvironment|sandbox", "安全环境"),
            ]
        }
        
        for layer, patterns in checks.items():
            for pattern, description in patterns:
                import re
                if re.search(pattern, code, re.IGNORECASE):
                    results[layer]["passed"].append(description)
                else:
                    results[layer]["failed"].append(description)
        
        # 计算得分
        total_checks = sum(
            len(v["passed"]) + len(v["failed"]) 
            for v in results.values()
        )
        passed_checks = sum(
            len(v["passed"]) 
            for v in results.values()
        )
        
        results["score"] = round(passed_checks / total_checks * 100, 1) if total_checks > 0 else 0
        results["grade"] = cls._grade(results["score"])
        
        return results
    
    @classmethod
    def _grade(cls, score: float) -> str:
        if score >= 90: return "A+ (优秀)"
        if score >= 80: return "A (良好)"
        if score >= 70: return "B (一般)"
        if score >= 60: return "C (需改进)"
        return "D (不符合)"


class SecurityAuditor:
    """安全审计器 - 检查零信任安全合规性"""
    
    CHECKLIST = {
        "key_storage": [
            ("无硬编码密钥", "代码中不含 api_key = 'xxx'"),
            ("Vault 存储", "使用 Vault 存储主密钥"),
            ("环境变量隔离", "不直接读取敏感环境变量"),
        ],
        "credential_lifecycle": [
            ("动态生成", "运行时生成临时凭证"),
            ("TTL 限制", "凭证有明确的过期时间"),
            ("自动清理", "凭证用完自动撤销"),
        ],
        "execution_security": [
            ("安全环境", "使用 SecureEnvironment"),
            ("最小权限", "执行环境只有必要权限"),
            ("日志脱敏", "日志中不输出完整密钥"),
        ]
    }
    
    RISK_PATTERNS = [
        (r"api_key\s*=\s*['\"]sk-", "🔴 硬编码 API Key"),
        (r"os\.environ\.get\(['\"](API_KEY|SECRET)", "🟡 直接读取敏感环境变量"),
        (r"print.*api_key|log.*api_key", "🔴 日志输出密钥"),
        (r"Authorization.*\+.*api_key", "🟡 密钥拼接"),
    ]
    
    @classmethod
    def audit_code(cls, code: str) -> dict:
        """审计代码安全"""
        results = {
            "risks": [],
            "compliance": {
                "key_storage": {"passed": [], "failed": []},
                "credential_lifecycle": {"passed": [], "failed": []},
                "execution_security": {"passed": [], "failed": []},
            }
        }
        
        # 检测风险模式
        import re
        for pattern, risk_desc in cls.RISK_PATTERNS:
            if re.search(pattern, code, re.IGNORECASE):
                results["risks"].append(risk_desc)
        
        # 检测合规项
        compliance_checks = {
            "key_storage": [
                (r"SimpleVault|vault\.store", "Vault 存储"),
                (r"os\.environ\.get.*API_KEY", "直接读取环境变量", True),  # 反向检查
            ],
            "credential_lifecycle": [
                (r"create_dynamic_secret|temp.*credential", "动态凭证"),
                (r"ttl|expires_at", "TTL 限制"),
            ],
            "execution_security": [
                (r"SecureEnvironment", "安全环境"),
                (r"sanitize|mask.*key", "日志脱敏"),
            ]
        }
        
        for category, checks in compliance_checks.items():
            for check in checks:
                if len(check) == 2:
                    pattern, description = check
                    reverse = False
                else:
                    pattern, description, reverse = check
                
                found = re.search(pattern, code, re.IGNORECASE)
                if (found and not reverse) or (not found and reverse):
                    results["compliance"][category]["passed"].append(description)
                else:
                    results["compliance"][category]["failed"].append(description)
        
        # 计算风险等级
        if len(results["risks"]) == 0:
            results["risk_level"] = "🟢 低风险"
        elif len(results["risks"]) <= 2:
            results["risk_level"] = "🟡 中风险"
        else:
            results["risk_level"] = "🔴 高风险"
        
        return results


# ============== 报告生成 ==============

def generate_architecture_report(analysis: dict) -> str:
    """生成架构分析报告"""
    report = f"""
## 📊 架构分析报告

### 总体评分: {analysis['score']}/100 - {analysis['grade']}

### 各层分析

#### 1. Session State 层
- ✅ 符合: {', '.join(analysis['session_layer']['passed']) or '无'}
- ❌ 缺失: {', '.join(analysis['session_layer']['failed']) or '无'}

#### 2. Harness Control 层
- ✅ 符合: {', '.join(analysis['harness_layer']['passed']) or '无'}
- ❌ 缺失: {', '.join(analysis['harness_layer']['failed']) or '无'}

#### 3. Sandbox Execution 层
- ✅ 符合: {', '.join(analysis['sandbox_layer']['passed']) or '无'}
- ❌ 缺失: {', '.join(analysis['sandbox_layer']['failed']) or '无'}

### 改进建议
"""
    
    # 根据缺失项生成建议
    all_failed = (
        analysis['session_layer']['failed'] +
        analysis['harness_layer']['failed'] +
        analysis['sandbox_layer']['failed']
    )
    
    if all_failed:
        report += "\n优先级改进项:\n"
        for i, item in enumerate(all_failed[:5], 1):
            report += f"{i}. 实现 {item}\n"
    else:
        report += "\n🎉 架构符合三层解耦原则！\n"
    
    return report


def generate_security_report(audit: dict) -> str:
    """生成安全审计报告"""
    report = f"""
## 🔒 安全审计报告

### 风险等级: {audit['risk_level']}

### 发现的风险
"""
    
    if audit["risks"]:
        for risk in audit["risks"]:
            report += f"- {risk}\n"
    else:
        report += "- ✅ 未发现明显安全风险\n"
    
    report += "\n### 合规性检查\n"
    
    for category, items in audit["compliance"].items():
        category_name = {
            "key_storage": "密钥存储",
            "credential_lifecycle": "凭证生命周期",
            "execution_security": "执行安全"
        }.get(category, category)
        
        report += f"\n#### {category_name}\n"
        report += f"- ✅ 符合: {', '.join(items['passed']) or '无'}\n"
        report += f"- ❌ 缺失: {', '.join(items['failed']) or '无'}\n"
    
    return report


# ============== 代码生成 ==============

def generate_optimized_template() -> str:
    """生成优化模板代码说明"""
    return """
优化模板应包含以下结构：

1. Session State 层: 管理调用历史、用户上下文
2. Harness Control 层: 任务调度、安全策略、连接池
3. Sandbox Execution 层: API 调用封装、资源隔离

根据你的实际技术栈实现即可，关键是保持三层分离。
"""


# ============== 主 Agent 类 ==============

class AgentSecurityArchitect:
    """
    Agent 架构与安全顾问主类
    """
    
    def __init__(self):
        self.architecture_analyzer = ArchitectureAnalyzer()
        self.security_auditor = SecurityAuditor()
    
    def analyze(self, code: str) -> str:
        """
        分析代码架构和安全性
        
        Args:
            code: 要分析的代码字符串
            
        Returns:
            完整的分析报告
        """
        # 架构分析
        arch_analysis = self.architecture_analyzer.analyze_code(code)
        arch_report = generate_architecture_report(arch_analysis)
        
        # 安全审计
        sec_audit = self.security_auditor.audit_code(code)
        sec_report = generate_security_report(sec_audit)
        
        # 综合建议
        recommendations = self._generate_recommendations(arch_analysis, sec_audit)
        
        return f"""
{arch_report}

{sec_report}

## 🛠️ 重构建议

{recommendations}

## 📋 快速检查清单

### 架构检查
- [ ] 是否有独立的 Session 类管理状态？
- [ ] 是否有 Harness 层处理调度和安全？
- [ ] 是否有 Sandbox 层隔离执行？
- [ ] 三层之间是否通过接口通信？

### 安全检查
- [ ] 是否使用 Vault 存储主密钥？
- [ ] 是否动态生成临时凭证？
- [ ] 是否使用 SecureEnvironment？
- [ ] 日志是否脱敏处理？

## 📚 相关资源

- 架构文档: 三层架构设计指南
- 优化模板: 符合最佳实践的代码结构参考
- 重构示例: 实际项目优化案例
- 安全模块: 密钥管理和凭证生命周期
- 性能模块: 连接池和异步处理
"""
    
    def _generate_recommendations(self, arch: dict, sec: dict) -> str:
        """生成综合建议"""
        recommendations = []
        
        # 架构建议
        if arch["score"] < 70:
            recommendations.append("🎯 **优先重构架构**: 当前架构得分较低，建议实施三层解耦重构")
        
        # 安全建议
        if sec["risk_level"] == "🔴 高风险":
            recommendations.append("🚨 **立即修复安全问题**: 发现硬编码密钥或敏感信息泄露")
        elif sec["risk_level"] == "🟡 中风险":
            recommendations.append("⚠️ **建议安全加固**: 部分安全措施缺失，建议实施零信任安全模型")
        
        # 渐进式建议
        recommendations.append("""
📈 **渐进式改进路径**:
1. **Week 1**: 实施零信任安全（密钥管理 + 动态凭证）
2. **Week 2**: 重构 Harness 层（连接池 + 调度器）
3. **Week 3**: 完善 Session 层（状态持久化）
4. **Week 4**: 性能优化（异步流水线 + 监控）
""")
        
        return "\n".join(recommendations)


# ============== 便捷函数 ==============

def analyze_agent(code: str) -> str:
    """
    快速分析 Agent 代码
    
    Usage:
        from agent_security_architect import analyze_agent
        report = analyze_agent(your_code)
        print(report)
    """
    agent = AgentSecurityArchitect()
    return agent.analyze(code)


# ============== CLI ==============

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Agent Architecture & Security Consultant"
    )
    parser.add_argument("--analyze", "-a", help="Path to code file to analyze")
    parser.add_argument("--template", "-t", action="store_true", help="Generate optimized template")
    
    args = parser.parse_args()
    
    if args.analyze:
        with open(args.analyze, 'r') as f:
            code = f.read()
        
        agent = AgentSecurityArchitect()
        report = agent.analyze(code)
        print(report)
    
    elif args.template:
        print(generate_optimized_template())
    
    else:
        parser.print_help()
