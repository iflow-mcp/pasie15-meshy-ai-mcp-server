#!/usr/bin/env python3
import asyncio
import json
import os
import sys

async def test_mcp():
    """测试MCP服务"""
    cmd = ["node", "/app/auto-mcp-upload/data/2779/dist/index.js"]
    
    # 启动进程
    process = await asyncio.create_subprocess_exec(
        *cmd,
        stdin=asyncio.subprocess.PIPE,
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE,
        env={**os.environ, "MESHY_API_KEY": "test_key_for_testing"}
    )
    
    # 等待启动
    await asyncio.sleep(1)
    
    try:
        # 发送初始化请求
        init_request = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "clientInfo": {"name": "test", "version": "1.0.0"}
            }
        }
        
        process.stdin.write((json.dumps(init_request) + "\n").encode())
        await process.stdin.drain()
        
        # 读取响应
        response_line = await asyncio.wait_for(process.stdout.readline(), timeout=10)
        if response_line:
            response = json.loads(response_line.decode().strip())
            print(f"初始化响应: {response.get('result', {}).get('serverInfo', {}).get('name', 'N/A')}")
        
        # 发送list_tools请求
        tools_request = {
            "jsonrpc": "2.0",
            "id": 2,
            "method": "tools/list",
            "params": {}
        }
        
        process.stdin.write((json.dumps(tools_request) + "\n").encode())
        await process.stdin.drain()
        
        # 读取工具列表
        tools_line = await asyncio.wait_for(process.stdout.readline(), timeout=10)
        if tools_line:
            tools_response = json.loads(tools_line.decode().strip())
            tools = tools_response.get("result", {}).get("tools", [])
            print(f"工具数量: {len(tools)}")
            for tool in tools:
                print(f"  - {tool.get('name')}: {tool.get('description', '')[:50]}...")
            return len(tools) > 0
    except asyncio.TimeoutError:
        print("超时")
        return False
    except Exception as e:
        print(f"错误: {e}")
        return False
    finally:
        process.terminate()
        await process.wait()

if __name__ == "__main__":
    result = asyncio.run(test_mcp())
    sys.exit(0 if result else 1)