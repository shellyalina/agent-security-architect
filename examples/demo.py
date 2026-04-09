#!/usr/bin/env python3
"""
Agent 架构与安全顾问 - 演示脚本
帮助你朋友快速体验这个 Agent
"""

import sys
# 根据你的实际安装路径修改
# sys.path.insert(0, '/path/to/your/openclaw/workspace')

from agent_security_architect import (
    AgentSecurityArchitect, 
    analyze_agent
)

# ============== 演示 1: 分析一个不符合三层架构的代码 ==============

def demo_bad_code():
    """演示分析不符合架构的代码"""
    
    print("=" * 60)
    print("演示 1: 分析不符合三层架构的代码")
    print("=" * 60)
    
    bad_code = '''
import os
import requests

class BadAgent:
    """不符合三层架构的示例"""
    
    def __init__(self):
        # ❌ 直接读取环境变量
        self.api_key = os.environ.get("OPENAI_API_KEY")
    
    def chat(self, message):
        # ❌ 直接调用 API，无 Session 记录
        # ❌ 无 Harness 层调度
        # ❌ 无 Sandbox 隔离
        response = requests.post(
            "https://api.openai.com/v1/chat/completions",
            headers={"Authorization": f"Bearer {self.api_key}"},
            json={"messages": [{"role": "user", "content": message}]}
        )
        return response.json()
'''
    
    print("\n📄 输入代码:")
    print(bad_code)
    print("\n" + "=" * 60)
    print("🔍 分析结果:")
    print("=" * 60)
    
    agent = AgentSecurityArchitect()
    report = agent.analyze(bad_code)
    
    # 打印关键部分
    lines = report.split('\n')
    for line in lines[:50]:  # 前50行
        print(line)
    
    print("\n... (完整报告见上方)")


# ============== 演示 2: 分析一个符合三层架构的代码 ==============

def demo_good_code():
    """演示分析符合架构的代码"""
    
    print("\n" + "=" * 60)
    print("演示 2: 分析符合三层架构的代码")
    print("=" * 60)
    
    good_code = '''
import sys
# sys.path.insert(0, '/path/to/your/workspace')

# 根据你的环境导入相应的模块
# from your_security_module import SimpleVault, SecureEnvironment
# from your_performance_module import ConnectionPool

class GoodAgent:
    """符合三层架构的示例"""
    
    def __init__(self):
        self.vault = SimpleVault()
        self.session = SessionState()
        self.harness = Harness()
        self.sandbox = Sandbox()
    
    async def initialize(self):
        # ✅ Layer 1: Session State
        self.session = SessionState()
        
        # ✅ Layer 2: Harness Control
        self.harness = Harness()
        await self.harness.initialize()
        
        # ✅ Layer 3: Sandbox Execution
        self.sandbox = Sandbox(self.harness)
    
    async def chat(self, message):
        # ✅ 记录调用
        self.session.record_call(message)
        
        # ✅ 在安全环境中执行
        creds = await self.harness.get_credentials()
        with SecureEnvironment(creds):
            return await self.sandbox.call_api(message)

class SessionState:
    """✅ Layer 1: Session State"""
    def __init__(self):
        self.call_count = 0
        self.history = []
    
    def record_call(self, message):
        self.call_count += 1
        self.history.append(message)

class Harness:
    """✅ Layer 2: Harness Control"""
    def __init__(self):
        self.vault = SimpleVault()
        self.pool = ConnectionPool()
    
    async def initialize(self):
        await self.pool.initialize(['openai'])
    
    async def get_credentials(self):
        return self.vault.create_dynamic_secret('openai', ttl=3600)
    
    async def execute_with_security(self, func, *args):
        creds = await self.get_credentials()
        with SecureEnvironment(creds):
            return await func(*args)

class Sandbox:
    """✅ Layer 3: Sandbox Execution"""
    def __init__(self, harness):
        self.harness = harness
    
    async def call_api(self, message):
        # 实际 API 调用
        pass
'''
    
    print("\n📄 输入代码:")
    print(good_code[:500] + "\n... (truncated)")
    print("\n" + "=" * 60)
    print("🔍 分析结果:")
    print("=" * 60)
    
    agent = AgentSecurityArchitect()
    report = agent.analyze(good_code)
    
    lines = report.split('\n')
    for line in lines[:50]:
        print(line)
    
    print("\n... (完整报告见上方)")


# ============== 演示 3: 生成优化模板 ==============

def demo_template():
    """演示生成优化模板"""
    
    print("\n" + "=" * 60)
    print("演示 3: 生成优化模板")
    print("=" * 60)
    
    from agent_security_architect import generate_optimized_template
    
    template = generate_optimized_template()
    print("\n📝 生成的模板代码:")
    print(template)


# ============== 主入口 ==============

def main():
    """运行所有演示"""
    
    print("""
╔══════════════════════════════════════════════════════════╗
║     Agent 架构与安全顾问 - 演示                          ║
║     Architecture & Security Consultant for Agents        ║
╚══════════════════════════════════════════════════════════╝

这个 Agent 帮助你和你的朋友：
1. 分析现有 Agent 代码的架构问题
2. 检查安全风险和密钥管理
3. 提供重构建议和改进路径
4. 生成符合最佳实践的代码模板
""")
    
    # 运行演示
    demo_bad_code()
    demo_good_code()
    # demo_template()  # 模板太长，先注释掉
    
    print("\n" + "=" * 60)
    print("✅ 演示完成！")
    print("=" * 60)
    print("""
📚 如何使用:

1. 分析你的代码:
   python agent_security_architect.py -a your_code.py

2. 在 Python 中使用:
   from agent_security_architect import analyze_agent
   report = analyze_agent(your_code)
   print(report)

3. 查看完整文档:
   cat SKILL.md

📁 文件位置:
   skills/04-AI系统/agent-security-architect/
""")


if __name__ == "__main__":
    main()
