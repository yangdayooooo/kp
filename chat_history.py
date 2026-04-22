"""
企业知识库 - 对话历史管理模块
"""
import json
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Optional
import config


class ChatHistory:
    """对话历史管理器"""
    
    def __init__(self, session_id: str = "default"):
        self.session_id = session_id
        self.history_file = config.HISTORY_DIR / f"{session_id}.json"
        self.messages: List[Dict] = []
        self._load_history()
    
    def _load_history(self):
        """加载历史记录"""
        if self.history_file.exists():
            try:
                with open(self.history_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.messages = data.get('messages', [])
                    print(f"✅ 已加载历史记录: {len(self.messages)} 条消息")
            except Exception as e:
                print(f"⚠️ 加载历史记录失败: {e}")
                self.messages = []
        else:
            self.messages = []
    
    def save_history(self):
        """保存历史记录"""
        data = {
            'session_id': self.session_id,
            'updated_at': datetime.now().isoformat(),
            'messages': self.messages
        }
        
        with open(self.history_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def add_message(self, role: str, content: str):
        """添加消息"""
        message = {
            'role': role,
            'content': content,
            'timestamp': datetime.now().isoformat()
        }
        self.messages.append(message)
        self.save_history()
    
    def get_messages(self, limit: int = None) -> List[Dict]:
        """获取消息列表"""
        if limit:
            return self.messages[-limit:]
        return self.messages
    
    def get_formatted_history(self, limit: int = 10) -> str:
        """获取格式化的历史记录（用于提示词）"""
        recent_messages = self.messages[-limit:]
        formatted = []
        
        for msg in recent_messages:
            role = "用户" if msg['role'] == 'user' else "助手"
            formatted.append(f"{role}: {msg['content']}")
        
        return "\n".join(formatted)
    
    def clear_history(self):
        """清空历史记录"""
        self.messages = []
        if self.history_file.exists():
            self.history_file.unlink()
        print("✅ 已清空历史记录")
    
    @staticmethod
    def list_sessions() -> List[str]:
        """列出所有会话"""
        sessions = []
        if config.HISTORY_DIR.exists():
            for file in config.HISTORY_DIR.glob("*.json"):
                sessions.append(file.stem)
        return sessions
    
    @staticmethod
    def delete_session(session_id: str):
        """删除会话"""
        history_file = config.HISTORY_DIR / f"{session_id}.json"
        if history_file.exists():
            history_file.unlink()
            print(f"✅ 已删除会话: {session_id}")
