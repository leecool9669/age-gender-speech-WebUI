# -*- coding: utf-8 -*-
"""Wav2Vec2 年龄与性别识别 WebUI 演示界面（不加载真实模型权重）。"""
from __future__ import annotations

import gradio as gr


def fake_load_model():
    """模拟加载模型，实际不下载权重，仅用于界面演示。"""
    return "模型状态：Wav2Vec2-Large-Robust-24-ft-age-gender 已就绪（演示模式，未加载真实权重）"


def fake_predict(audio):
    """模拟对上传音频进行年龄与性别预测并返回可视化描述。"""
    if audio is None:
        return "请上传或录制一段语音后再点击「执行预测」。"
    return (
        "【演示结果】\n"
        "年龄估计：约 32 岁（示例值，未加载真实模型）。\n"
        "性别概率：女性 0.85，男性 0.12，儿童 0.03。\n"
        "说明：当前为演示模式，未实际加载模型，以上为占位输出。"
    )


def build_ui():
    with gr.Blocks(title="Wav2Vec2 年龄与性别识别 WebUI") as demo:
        gr.Markdown("## Wav2Vec2-Large-Robust-24-ft-age-gender · 年龄与性别识别演示")
        gr.Markdown(
            "本界面以交互方式展示基于 Wav2Vec2 的语音年龄与性别识别模型的典型使用流程，"
            "包括模型加载状态、音频输入与年龄/性别预测结果展示。"
        )

        with gr.Row():
            load_btn = gr.Button("加载模型（演示）", variant="primary")
            status_box = gr.Textbox(label="模型状态", value="尚未加载", interactive=False)
        load_btn.click(fn=fake_load_model, outputs=status_box)

        with gr.Tabs():
            with gr.Tab("年龄与性别预测"):
                gr.Markdown(
                    "上传或录制一段语音，模型将输出估计年龄（0～100 岁）及性别（儿童/女性/男性）概率。"
                )
                audio_in = gr.Audio(
                    label="上传或录制语音",
                    type="filepath",
                    sources=["upload", "microphone"],
                )
                out = gr.Textbox(label="预测结果说明", lines=6, interactive=False)
                run_btn = gr.Button("执行预测（演示）")
                run_btn.click(fn=fake_predict, inputs=audio_in, outputs=out)

        gr.Markdown("---\n*说明：当前为轻量级演示界面，未实际下载与加载任何大规模模型参数。*")

    return demo


def main():
    app = build_ui()
    app.launch(server_name="127.0.0.1", server_port=7860, share=False)


if __name__ == "__main__":
    main()
