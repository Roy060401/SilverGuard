# Evaluation and Limitations

## Current internal validation result

当前 `PP-OCRv6_tiny_rec_merged_v14_320` 识别模型在同一组 5,316 张真实裁剪验证样本上的内部记录为：

| Task | Exact recognition |
| --- | ---: |
| Blood pressure crops | 96.21% |
| Glucose crops | 69.49% |
| Overall crops | 92.83% |

这些数据衡量的是已经裁剪出的数字区域，不是相机完整画面、连续扫描或公开 API 的端到端准确率。验证集和原始健康设备图片未随公开仓库发布，因此该结果不是第三方认证，也不能推断所有设备、光线、反光和拍摄角度都能达到同等效果。

## Expected input

- 血压计屏幕清晰可见
- 收缩压、舒张压和脉搏数字未被遮挡
- 避免严重反光、运动模糊和过度倾斜
- 图片中不应包含与识别无关的个人身份信息

## Required confirmation

API 结果必须由用户核对。低置信度、字段关系异常或画面质量不足时，服务应返回 `uncertain` 或 `failed`，而不是猜测数值。

公网 Beta 上线时使用三张公开标注整图做了冒烟验证：一张 `137/81/68` 完全正确并返回 `success`；另外两张存在心率候选不足，服务返回 `uncertain` 和 `needs_confirmation: true`。这只验证了服务路径与保守门控，不构成端到端准确率统计。

## Not a medical device claim

SilverGuard OCR API 只辅助读取设备显示数字，不测量血压，不判断健康状态，也不提供诊断或治疗建议。
