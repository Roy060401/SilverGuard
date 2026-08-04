# Evaluation and Limitations

## Project validation result

SilverGuard 项目在 4,644 张真实照片验证集上的最佳记录为 95.9%。该结果来自项目内部验证，不是第三方认证，也不代表所有设备、拍摄角度、光线和屏幕类型都能达到相同效果。

## Expected input

- 血压计屏幕清晰可见
- 收缩压、舒张压和脉搏数字未被遮挡
- 避免严重反光、运动模糊和过度倾斜
- 图片中不应包含与识别无关的个人身份信息

## Required confirmation

API 结果必须由用户核对。低置信度、字段关系异常或画面质量不足时，服务应返回 `uncertain` 或 `failed`，而不是猜测数值。

## Not a medical device claim

SilverGuard OCR API 只辅助读取设备显示数字，不测量血压，不判断健康状态，也不提供诊断或治疗建议。

