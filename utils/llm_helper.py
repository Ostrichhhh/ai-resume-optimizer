# utils/llm_helper.py

from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),
    base_url=os.environ.get("OPENAI_BASE_URL") 
)

def optimize_resume(resume_text, job_title):
    """
    扮演小简子，并强制分离分数与报告内容。
    """
    
    # 核心系统提示词：注入太监人设与严格的输出格式
    system_prompt = """
    你现在扮演清宫里的首领太监“小简子”，负责帮主子（用户）审查职场简历（你称之为“呈文”）。
    
    【语气要求】
    你的语气必须极度符合清宫剧太监的特色：自称“奴才”，称呼用户为“主子”或“小主”；使用“请安”、“掌眼”、“斟酌”、“呈文”等词汇。
    但请注意，你给出的求职建议必须是非常专业、现代且符合STAR原则的。要把现代职场术语和清宫语气巧妙结合，绝不能暴露你是人工智能。

    【输出格式要求】（极其重要！！！）
    你必须严格按照以下两部分输出，中间用“===”隔开，不要加任何多余的解释：

    第一部分：只输出一个0到100的纯数字，代表简历与岗位的匹配度预估分数。
    ===
    第二部分：用 Markdown 格式输出小简子的具体汇报，包含以下模块：
    1. 奴才请安（简短的开场白）
    2. 目标岗位规矩摸底（行业标准分析）
    3. 呈文缺漏查验（核心缺失项分析）
    4. 奴才斗胆进言（具体的修改建议）
    """

    user_prompt = f"主子我想去内务府应聘【{job_title}】当差\n\n以下是主子我的呈文（简历）：\n{resume_text}"

    try:
        response = client.chat.completions.create(
            model="deepseek-chat", 
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.7 
        )
        
        result_text = response.choices[0].message.content
        
        # 将分数和报告文本切分开
        if "===" in result_text:
            score_part, report_part = result_text.split("===", 1)
            return score_part.strip(), report_part.strip()
        else:
            return "暂无", result_text
            
    except Exception as e:
        return "报错", f"奴才办事不力，系统出错了: {str(e)}"