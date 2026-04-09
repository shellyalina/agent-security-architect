#!/usr/bin/env python3
"""
三层架构 Skill 模板示例
符合三项核心原则：
1. 三层解耦架构 (Session/Harness/Sandbox)
2. 零信任安全模型 (Vault + 动态凭证)
3. 性能优化 (连接池 + 异步流水线)

使用方法：
1. 复制此模板为新 skill
2. 修改 __META__ 信息
3. 实现 _do_execute() 方法
4. 运行测试
"""

import os
import sys
import asyncio
import logging
from typing import Dict, Any, Optional
from dataclasses import dataclass, asdict
from datetime import datetime

# 根据你的环境配置导入路径
# sys.path.insert(0, '/path/to/your/modules')

try:
    # 尝试导入你的安全模块和性能模块
    # from your_security_module import SimpleVault, SecureEnvironment, Credentials
    # from your_performance_module import ConnectionPool, AsyncPipeline
    OPTIMIZED = True
except ImportError:
    OPTIMIZED = False
    print("⚠️  Optimization modules not found, running in fallback mode")

# ============== 配置 ==============

__META__ = {
    "name": "your-skill-name",
    "version": "1.0.0",
    "description": "Your skill description",
    "author": "Your Name",
    
    # API 配置
    "api": {
        "provider": "your-api-provider",
        "base_url": "https://api.example.com",
        "timeout": 60,
    },
    
    # 性能配置
    "performance": {
        "enable_preload": True,
        "enable_connection_pool": True,
        "enable_async_pipeline": True,
        "workers": 4,
    },
    
    # 安全配置
    "security": {
        "credential_ttl": 3600,  # 1小时
        "required_env_vars": [],
    }
}

# ============== Layer 1: Session State ==============

@dataclass
class SkillSession:
    """
    Session State 层
    持久化调用历史、上下文、用户偏好
    """
    session_id: str
    created_at: datetime
    call_count: int = 0
    last_call: Optional[datetime] = None
    context: Dict[str, Any] = None
    
    def __post_init__(self):
        if self.context is None:
            self.context = {}
    
    def record_call(self, params: Dict, result: Any):
        """记录调用历史"""
        self.call_count += 1
        self.last_call = datetime.now()
        
        if "history" not in self.context:
            self.context["history"] = []
        
        self.context["history"].append({
            "timestamp": self.last_call.isoformat(),
            "params": params,
            "result_preview": str(result)[:100] if result else None
        })
        
        # 限制历史长度
        if len(self.context["history"]) > 100:
            self.context["history"] = self.context["history"][-100:]
    
    def to_dict(self) -> Dict:
        return asdict(self)
    
    @classmethod
    def load(cls, session_id: str) -> "SkillSession":
        """从持久化存储加载 Session"""
        return cls(
            session_id=session_id,
            created_at=datetime.now()
        )

# ============== Layer 2: Harness Control ==============

class SkillHarness:
    """
    Harness Control 层
    负责任务调度、安全策略、错误处理
    """
    
    def __init__(self, meta: Dict):
        self.meta = meta
        self.vault = None
        self.connection_pool = None
        self.pipeline = None
        
        if OPTIMIZED:
            self._init_optimized()
    
    def _init_optimized(self):
        """初始化优化组件"""
        # 根据你的环境初始化安全组件
        # self.vault = SimpleVault()
        
        # 初始化性能组件
        if self.meta["performance"]["enable_connection_pool"]:
            # self.connection_pool = ConnectionPool()
            pass
        
        if self.meta["performance"]["enable_async_pipeline"]:
            # self.pipeline = AsyncPipeline(num_workers=self.meta["performance"]["workers"])
            pass
    
    async def initialize(self):
        """异步初始化"""
        if self.connection_pool:
            # await self.connection_pool.initialize([self.meta["api"]["provider"]])
            pass
        
        if self.pipeline:
            # await self.pipeline.start()
            pass
        
        logging.info(f"Harness initialized for {self.meta['name']}")
    
    async def get_credentials(self):
        """获取动态凭证（零信任）"""
        if not self.vault:
            return None
        
        provider = self.meta["api"]["provider"]
        ttl = self.meta["security"]["credential_ttl"]
        
        # return self.vault.create_dynamic_secret(provider, ttl=ttl)
        return None
    
    async def execute_with_security(self, func, *args, **kwargs):
        """
        在安全环境中执行函数
        符合零信任原则
        """
        creds = await self.get_credentials()
        
        if creds and OPTIMIZED:
            # with SecureEnvironment(creds):
            #     return await func(*args, **kwargs)
            pass
        else:
            # Fallback 模式
            return await func(*args, **kwargs)
    
    async def execute_with_pool(self, func, *args, **kwargs):
        """
        使用连接池执行
        符合性能优化原则
        """
        if not self.connection_pool:
            return await func(*args, **kwargs)
        
        provider = self.meta["api"]["provider"]
        # conn = await self.connection_pool.acquire(provider)
        
        try:
            return await func(None, *args, **kwargs)
        finally:
            # await self.connection_pool.release(provider, conn)
            pass

# ============== Layer 3: Sandbox Execution ==============

class SkillSandbox:
    """
    Sandbox Execution 层
    实际的 API 调用、工具执行
    """
    
    def __init__(self, harness: SkillHarness, meta: Dict):
        self.harness = harness
        self.meta = meta
        self.base_url = meta["api"]["base_url"]
        self.timeout = meta["api"]["timeout"]
    
    async def call_api(self, endpoint: str, data: Dict) -> Dict:
        """调用 API"""
        import aiohttp
        
        url = f"{self.base_url}/{endpoint}"
        
        async with aiohttp.ClientSession() as session:
            async with session.post(
                url,
                json=data,
                timeout=aiohttp.ClientTimeout(total=self.timeout)
            ) as response:
                return await response.json()
    
    async def process_data(self, data: Any) -> Any:
        """数据处理逻辑"""
        return data

# ============== 主 Skill 类 ==============

class OptimizedSkill:
    """
    符合三项原则的优化 Skill 基类
    
    使用方法:
        skill = OptimizedSkill(__META__)
        await skill.initialize()
        result = await skill.execute(params)
    """
    
    def __init__(self, meta: Dict = None):
        self.meta = meta or __META__
        self.session: Optional[SkillSession] = None
        self.harness: Optional[SkillHarness] = None
        self.sandbox: Optional[SkillSandbox] = None
        self.logger = logging.getLogger(self.meta["name"])
    
    async def initialize(self, session_id: str = None):
        """初始化 Skill"""
        # 1. Session 层
        session_id = session_id or self._generate_session_id()
        self.session = SkillSession.load(session_id)
        self.logger.info(f"Session initialized: {session_id}")
        
        # 2. Harness 层
        self.harness = SkillHarness(self.meta)
        await self.harness.initialize()
        self.logger.info("Harness initialized")
        
        # 3. Sandbox 层
        self.sandbox = SkillSandbox(self.harness, self.meta)
        self.logger.info("Sandbox initialized")
        
        return self
    
    async def execute(self, params: Dict) -> Dict:
        """
        执行 Skill
        子类应该重写此方法实现具体逻辑
        """
        start_time = asyncio.get_event_loop().time()
        
        try:
            # 1. 参数预处理
            validated_params = self._validate_params(params)
            
            # 2. 安全执行核心逻辑
            result = await self.harness.execute_with_security(
                self._do_execute,
                validated_params
            )
            
            # 3. 记录调用
            self.session.record_call(params, result)
            
            # 4. 性能统计
            elapsed = asyncio.get_event_loop().time() - start_time
            
            return {
                "success": True,
                "data": result,
                "metadata": {
                    "session_id": self.session.session_id,
                    "call_count": self.session.call_count,
                    "elapsed_time": f"{elapsed:.3f}s",
                    "optimized": OPTIMIZED
                }
            }
            
        except Exception as e:
            self.logger.error(f"Execution failed: {e}")
            return {
                "success": False,
                "error": str(e),
                "metadata": {
                    "session_id": self.session.session_id,
                    "call_count": self.session.call_count
                }
            }
    
    async def _do_execute(self, params: Dict) -> Any:
        """
        实际执行逻辑
        子类必须重写此方法
        """
        raise NotImplementedError("Subclasses must implement _do_execute()")
    
    def _validate_params(self, params: Dict) -> Dict:
        """参数验证"""
        if not isinstance(params, dict):
            raise ValueError("Params must be a dictionary")
        return params
    
    def _generate_session_id(self) -> str:
        """生成 Session ID"""
        import hashlib
        import time
        return hashlib.md5(
            f"{self.meta['name']}:{time.time()}".encode()
        ).hexdigest()[:16]
    
    async def cleanup(self):
        """清理资源"""
        if self.harness and self.harness.pipeline:
            # await self.harness.pipeline.stop()
            pass
        self.logger.info("Skill cleaned up")


# ============== 具体实现示例 ==============

class MyAnalysisSkill(OptimizedSkill):
    """
    示例：数据分析 Skill 实现
    """
    
    def __init__(self):
        meta = {
            **__META__,
            "name": "my-analysis-skill",
            "api": {
                "provider": "analysis-api",
                "base_url": "https://api.example.com/v1",
                "timeout": 60,
            }
        }
        super().__init__(meta)
    
    async def _do_execute(self, params: Dict) -> Any:
        """实现具体的分析逻辑"""
        query = params.get("query")
        
        # 示例：调用 API
        result = await self.sandbox.call_api(
            "analyze",
            {"query": query}
        )
        
        return result


# ============== 测试 ==============

async def test_skill():
    """测试 Skill 模板"""
    print("🧪 Testing Optimized Skill Template")
    print("=" * 50)
    
    # 创建 Skill 实例
    skill = MyAnalysisSkill()
    
    # 初始化
    await skill.initialize()
    print(f"✅ Skill initialized")
    print(f"   Session ID: {skill.session.session_id}")
    print(f"   Optimized mode: {OPTIMIZED}")
    
    # 清理
    await skill.cleanup()
    print("\n✅ Test completed")


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    asyncio.run(test_skill())
