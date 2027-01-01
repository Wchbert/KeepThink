from pathlib import Path

from app.process.import_.agent.state import ImportGraphState
from app.shared.runtime.logger import logger, step_log


@step_log("resolve_input_file")
def resolve_input_file(state: ImportGraphState) -> ImportGraphState:
    """
    入口识别服务：
    1. 校验 local_file_path
    2. 识别文件类型（PDF / Markdown）
    3. 回写 is_pdf_read_enabled / is_md_read_enabled
    4. 回写 pdf_path / md_path / file_title
    """
    # 1. 校验 local_file_path
    local_file_path:str = state.get("local_file_path")
    if local_file_path is None:
        logger.error(f"local_file_path为空，业务阻塞，无法继续")
        raise ValueError(f"local_file_path为空，业务阻塞，无法继续")

    # 2. 识别文件类型（PDF / Markdown）
    if local_file_path.lower().endswith(".pdf"):
        state["is_pdf_read_enabled"] = True
        state["is_md_read_enabled"] = False
        state["pdf_path"] = local_file_path
    elif local_file_path.lower().endswith(".md"):
        state["is_md_read_enabled"] = True
        state["is_pdf_read_enabled"] = False
        state["md_path"] = local_file_path
    else:
        logger.warning("文件类型不符合要求，应为MD或PDF")
        return state
    # 3. 获取file_title
    state["file_title"] = Path(local_file_path).stem

    return state