#!/usr/bin/env python3
"""版本文档结构门禁；仅检查文档，不写入文件，不判断授权与业务正确性。"""
import argparse
import re
from pathlib import Path


def compact(text):
    return re.sub(r"[\W_]+", "", text.casefold())


def contains(text, *alternatives):
    normalized = compact(text)
    return any(compact(word) in normalized for word in alternatives)


def mermaid(text):
    return bool(re.search(r"^\s*`{3,}\s*mermaid\s*\n[\s\S]*?^\s*`{3,}\s*$", text, re.I | re.M))


def infer_docs(version):
    for parent in (version, *version.parents):
        if parent.name == "docs":
            return parent
    # 支持自定义 docs 目录名下的 versions/vN-slug。
    if version.parent.name == "versions":
        return version.parent.parent
    return None


def main():
    parser = argparse.ArgumentParser(description="版本文档门禁（只读检查）")
    parser.add_argument("--version-dir", required=True, type=Path)
    parser.add_argument("--mode", required=True, choices=("standard", "backend", "bugfix"))
    parser.add_argument("--stage", required=True, choices=("prd", "plan", "closeout"))
    parser.add_argument("--docs-root", type=Path)
    parser.add_argument("--skip-demo", action="store_true")
    args = parser.parse_args()
    version = args.version_dir.expanduser().resolve()
    docs = args.docs_root.expanduser().resolve() if args.docs_root else infer_docs(version)
    failures = []

    def check(ok, label, fix):
        if ok:
            print(f"[通过] {label}")
        else:
            failures.append(label)
            print(f"[缺项] {label}；修复建议：{fix}")

    def read(path):
        try:
            text = path.read_text(encoding="utf-8-sig")
        except (OSError, UnicodeError) as exc:
            check(False, f"{path.name} 可读且非空", f"创建有效 UTF-8 文件并补齐内容（{exc}）")
            return ""
        check(bool(text.strip()), f"{path.name} 存在且非空", "补齐文档内容")
        return text

    print(f"版本门禁：模式={args.mode}，阶段={args.stage}，目录={version}")
    if args.skip_demo and (args.mode, args.stage) != ("standard", "plan"):
        print("[提示] --skip-demo 仅 standard 模式 plan 阶段生效；本次忽略，不豁免任何必检项。")

    if args.stage == "prd":
        if args.mode == "bugfix":
            text = read(version / "01-issues.md")
            for label, words in (
                ("问题列表", ("问题列表", "问题清单", "缺陷列表")),
                ("复现步骤", ("复现", "重现")),
                ("期望行为", ("期望", "预期")),
                ("优先级", ("优先级", "priority")),
            ):
                check(contains(text, *words), label, f"补充{label}区块或内容")
        else:
            text = read(version / "01-prd.md")
            dimensions = (
                ("目标与非目标", contains(text, "目标") and contains(text, "非目标", "范围外", "不做")),
                ("角色与权限", contains(text, "角色", "参与者") and contains(text, "权限")),
                ("数据与持久化", contains(text, "数据") and contains(text, "持久化", "存储", "保存")),
                ("异常与边界态", contains(text, "异常", "失败") and contains(text, "边界", "边界态")),
                ("外部依赖与成本", contains(text, "外部依赖", "第三方依赖") and contains(text, "成本", "费用")),
                ("老数据兼容/迁移", contains(text, "老数据", "旧数据", "历史数据") and contains(text, "兼容", "迁移")),
                ("验收场景", contains(text, "验收场景", "验收标准", "可测验收")),
            )
            for label, ok in dimensions:
                check(ok, label, "补充对应区块或内容；不涉及可标“不适用”")
            check(bool(re.search(r"\b(?:ADDED|MODIFIED|REMOVED)\b", text, re.I)),
                  "增量变更标记", "加入 ADDED / MODIFIED / REMOVED；不适用项填“无”")
            check(mermaid(text), "Mermaid 业务/状态流程图", "加入闭合的 ```mermaid 代码块")
            check(all(re.search(rf"\b{word}\b", text, re.I) for word in ("Given", "When", "Then")),
                  "Given / When / Then 验收场景", "补齐前置条件、动作和可观察结果")
            check(contains(text, "异常", "失败", "错误", "拒绝", "超时", "failure", "error"),
                  "异常/失败场景关键词", "补充至少一条异常或失败验收场景")
            if docs is None or not (docs / "CURRENT.md").is_file():
                print("[提示] 未找到 docs/CURRENT.md，建议首轮调研只读扫描代码并补齐基线；不阻断 prd。")
    elif args.stage == "plan":
        if args.mode == "standard":
            if args.skip_demo:
                print("[提示] 已按用户授权跳过 Demo 与 02-ui.md 校验")
            else:
                demo = version / "demo"
                check(demo.is_dir(), "demo/ 目录存在", "创建静态 Demo 目录")
                try:
                    entries = list(demo.rglob("*")) if demo.is_dir() else []
                    check(any(p.is_file() and p.suffix.lower() == ".html" for p in entries),
                          "Demo 包含 HTML 文件", "在 demo/ 添加至少一个 .html 文件")
                    check(not any(p.name == "node_modules" for p in entries),
                          "Demo 不含 node_modules", "移除依赖目录，改为无构建依赖的静态 HTML")
                except OSError as exc:
                    check(False, "Demo 目录可读", str(exc))
                read(version / "02-ui.md")
        text = read(version / "03-plan.md")
        if args.mode == "bugfix":
            check(contains(text, "根因", "修复顺序"), "根因/修复顺序", "补充根因与修复步骤")
            check(contains(text, "回归验证", "回归测试"), "回归验证", "补充回归验证方式与结果映射")
        else:
            for label, ok in (
                ("许可证兼容性", contains(text, "许可证", "许可协议", "license")),
                ("最近维护活跃度", contains(text, "维护活跃度", "维护活跃", "最近维护", "最近更新", "维护状态")),
                ("技术栈/体量契合度", contains(text, "技术栈", "体量") and contains(text, "契合", "适配", "匹配", "适用")),
                ("Mermaid 模块与数据流架构图", mermaid(text)),
                ("任务拆分", contains(text, "任务拆分", "任务分解", "实施步骤", "实现顺序")),
                ("验证映射", contains(text, "验证映射", "验收映射", "测试映射", "验证对应")),
            ):
                check(ok, label, f"在计划中补充{label}")
    else:
        if docs is None:
            check(False, "基线目录可定位", "使用 --docs-root 指定 CURRENT.md 所在目录")
        else:
            text = read(docs / "CURRENT.md")
            if args.mode != "bugfix":
                check(mermaid(text), "CURRENT Mermaid 架构图", "加入闭合的 ```mermaid 代码块")

    print(f"[结果] {'未通过：' + str(len(failures)) + ' 项缺失' if failures else '全部必检项通过'}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
