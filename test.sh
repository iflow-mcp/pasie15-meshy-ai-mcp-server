#!/bin/bash
cd /app/auto-mcp-upload/data/2779
export MESHY_API_KEY=test_key_for_testing

# 启动服务并发送请求
(
  echo '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{"tools":{}},"clientInfo":{"name":"test","version":"1.0.0"}}}'
  sleep 1
  echo '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}'
  sleep 1
) | timeout 10 node dist/index.js 2>&1 | head -20