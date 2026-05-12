import requests
import json

# ==================== SaaS 巨石控制器 ====================
class SaasController:
    def process(self, action: str, text: str) -> str:
        if action == "uppercase":
            return text.upper()
        elif action == "reverse":
            return text[::-1]
        elif action == "word_count":
            return str(len(text.split()))
        else:
            return "Unknown action"

# ==================== 原子化业务工具函数 ====================
def tool_uppercase(text: str) -> str:
    return text.upper()

def tool_reverse(text: str) -> str:
    return text[::-1]

def tool_word_count(text: str) -> str:
    return str(len(text.split()))

# ==================== MCP 风格工具 Schema ====================
TOOLS_SCHEMA = [
    {
        "name": "uppercase",
        "description": "Convert text to uppercase",
        "parameters": {
            "type": "object",
            "properties": {
                "text": {"type": "string", "description": "input text"}
            },
            "required": ["text"]
        }
    },
    {
        "name": "reverse",
        "description": "Reverse the input text",
        "parameters": {
            "type": "object",
            "properties": {
                "text": {"type": "string", "description": "input text"}
            },
            "required": ["text"]
        }
    },
    {
        "name": "word_count",
        "description": "Count words in text",
        "parameters": {
            "type": "object",
            "properties": {
                "text": {"type": "string", "description": "input text"}
            },
            "required": ["text"]
        }
    }
]

# ==================== Agent 调度器 ====================
class AgentScheduler:
    def __init__(self, model="qwen3.6:27b"):
        self.model = model
        self.tools = {
            "uppercase": tool_uppercase,
            "reverse": tool_reverse,
            "word_count": tool_word_count
        }

    def decide_tool(self, user_input: str) -> dict:
        prompt = f"""You are a tool selector. Based on the user's request, choose the most appropriate tool from the list and extract parameters.
        Available tools: {json.dumps(TOOLS_SCHEMA, indent=2)}
        User request: "{user_input}"
        Respond ONLY with a JSON object containing "tool" and "params" (a dict with parameter values). No other text."""
        resp = requests.post(
            "http://localhost:11434/api/chat",
            json={
                "model": self.model,
                "messages": [{"role": "user", "content": prompt}],
                "stream": False
            }
        )
        reply = resp.json()["message"]["content"]
        # 提取模型回复中的 JSON 部分
        json_start = reply.find('{')
        json_end = reply.rfind('}') + 1
        pure_json = reply[json_start:json_end]
        return json.loads(pure_json)

    def execute(self, user_input: str) -> str:
        decision = self.decide_tool(user_input)
        tool_name = decision["tool"]
        params = decision["params"]
        if tool_name in self.tools:
            return self.tools[tool_name](**params)
        else:
            return f"Unknown tool: {tool_name}"

import gradio as gr

def saas_pipeline(action: str, text: str) -> str:
    ctrl = SaasController()
    return ctrl.process(action, text)

def agent_pipeline(text: str) -> str:
    agent = AgentScheduler(model="qwen3.6:27b")
    return agent.execute(text)

with gr.Blocks(title="SaaS vs Agent 双轨对比") as demo:
    gr.Markdown("# 传统 SaaS 巨石架构 vs AI Agent (MCP) 对比")
    with gr.Row():
        with gr.Column():
            gr.Markdown("## SaaS 控制流")
            action = gr.Dropdown(choices=["uppercase", "reverse", "word_count"], label="选择操作")
            text_saas = gr.Textbox(label="输入文本")
            btn_saas = gr.Button("运行 SaaS")
            out_saas = gr.Textbox(label="SaaS 输出")
            btn_saas.click(saas_pipeline, inputs=[action, text_saas], outputs=out_saas)
        with gr.Column():
            gr.Markdown("## Agent 调度流")
            text_agent = gr.Textbox(label="用自然语言描述需求")
            btn_agent = gr.Button("运行 Agent")
            out_agent = gr.Textbox(label="Agent 输出")
            btn_agent.click(agent_pipeline, inputs=text_agent, outputs=out_agent)

if __name__ == "__main__":
    demo.launch(server_name="127.0.0.1", server_port=7860)